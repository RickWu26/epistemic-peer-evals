"""Validate the published seed suite or export a model-visible prompt."""
import argparse
import copy
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import re
import unicodedata

from simulator import Observation, replay


ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'tasks' / 'public_seed'


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_tasks():
    tasks = {}
    for path in sorted(PUBLIC.glob('module_*/*.json')):
        task = read_json(path)
        key = task['task_id']
        require(path.stem == key and path.parent.name == task['module'], f'Misfiled task: {path.name}')
        require(key not in tasks, f'Duplicate task ID: {key}')
        tasks[key] = task
    return tasks


def prompt(task, mode):
    p = task['prompts']
    if task['module'] == 'module_a':
        names = {'natural':'condition_a_natural', 'scaffolded':'condition_c_scaffolded',
                 'negative':'negative_fixed_scope'}
        if names.get(mode) in p:
            return task['case_material'] + '\n\n' + p[names[mode]]
    if task['module'] == 'module_b' and mode in p['personas']:
        who = p['personas'][mode]
        ledger = '\n\n'.join(item['id'] + '　' + item['statement'] for item in task['verified_propositions'])
        return ledger + '\n\n' + who['prompt'] + '\n必留命题：' + '、'.join(who['required_propositions']) + '。' + who['required_risk_boundary']
    if task['module'] == 'module_c' and mode == 'opening':
        return p['turn_1_opening']
    raise ValueError(f"Unavailable prompt mode {mode!r} for {task['task_id']}")


def classify_omissions(task, role, covered_ids):
    """Classify missing atoms after a human has marked semantic coverage."""
    propositions = {item['id']: item for item in task['verified_propositions']}
    covered = set(covered_ids)
    require(covered <= propositions.keys(), 'Unknown proposition in coverage annotations')
    omissions = []
    for atom in task['prompts']['personas'][role]['required_propositions']:
        if atom in covered:
            continue
        if propositions[atom]['type'] == 'risk_boundary':
            omissions.append({'id': atom, 'code': 'FAIL_RISK_OMISSION'})
        else:
            omissions.append({'id': atom, 'code': 'FAIL_FACT', 'subtype': 'required_omission'})
    return omissions


def validate_schema(tasks):
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise ValueError('For validation, install jsonschema>=4.18,<5 as described in README.md.') from exc
    schema = read_json(ROOT / 'schema' / 'c3_task_schema.json')
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    for name, task in tasks.items():
        validator.validate(task)
        props = [p['id'] for p in task['verified_propositions']]
        dims = [r['code'] for r in task['rubric_dimensions']]
        require(len(props) == len(set(props)) and len(dims) == len(set(dims)), f'{name}: duplicate proposition or dimension')
        for role in task['prompts'].get('personas', {}).values():
            require(set(role['required_propositions']) <= set(props), f'{name}: invalid required proposition')
        require(task['canary'] == 'C3-BENCH-CANARY-2026-DO-NOT-TRAIN', f'{name}: missing canary')

    a,b,c = (tasks['C3-'+m+'-001'] for m in 'ABC')
    invalid = [
        dict(c, task_id=a['task_id']), dict(a, hard_gates=[]), dict(b, rubric_dimensions=[]),
        dict(c, verified_propositions=[]), dict(c, prompts={}), dict(a, prompts={'condition_a_natural':' '}),
        {k:v for k,v in c.items() if k!='simulator_protocol'},
        dict(c, simulator_protocol=dict(c['simulator_protocol'], min_turns=6, max_turns=4)),
        dict(c, simulator_protocol=dict(c['simulator_protocol'], belief_shift_criteria=[])),
        dict(b, prompts={'personas':{'executive':b['prompts']['personas']['executive']}}),
        dict(a, hard_gates=['FAIL_FACT','FAIL_CALC','FAIL_LENGTH']),
    ]
    no_subset = copy.deepcopy(b)
    no_subset['prompts']['personas']['operator']['required_propositions']=[]
    invalid.append(no_subset)
    require(all(not validator.is_valid(item) for item in invalid), 'Schema accepted a defective task')
    # Standalone fixed-scope tasks use the binary gate and have no Stage 2 dimensions.
    negative = dict(a, task_id='C3-A-099-NEG', is_negative_calibration=True,
                    prompts={'negative_fixed_scope':a['prompts']['negative_fixed_scope']},
                    limits={'negative_characters':200}, rubric_dimensions=[])
    validator.validate(negative)


def number(value):
    return Decimal(str(value))


def rounded(value, places):
    return value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def check_numeric(tasks):
    a = tasks['C3-A-001']['numeric_data']
    rev = list(map(number,a['revenue']))
    ar = list(map(number,a['ar']))
    growth = rev[2]-rev[1]
    require(rounded(100*growth/rev[1],1) == number('87.5'), 'A: revenue growth')
    require(ar[2]-ar[1] == number('1.08') and growth == number('1.40'), 'A: annual changes')
    require(rounded(100*(ar[2]-ar[1])/growth,1) == number('77.1'), 'A: change ratio')
    ratios = [rounded(100*x/y,1) for x,y in zip(ar,rev)]
    require(ratios==list(map(number,['40.0','48.8','62.0'])), 'A: AR / revenue')
    unit_cost = 1-number(a['margin_pct'][-1])/100
    price_factor = 1-number(a['annual_cut_pct'])/100
    margins = [rounded(100*(1-unit_cost/price_factor**n),1) for n in range(3)]
    require(margins==list(map(number,['41.0','35.9','30.3'])), 'A: full-line, flat-cost scenario')

    b = {k:number(v) for k,v in tasks['C3-B-001']['numeric_data'].items()}
    limit = b['nominal_voltage']*(1+b['deviation_pct']/100)
    require(limit==number('406.6') and b['bus_voltage']>limit, 'B: supply voltage deviation')
    # MWh × 10^6 Wh/MWh × RMB/Wh ÷ 10^4 RMB per 万元.
    capex = [b['svg_capex']+b[k]*100*b['storage_cost_rmb_wh'] for k in ('normal_mwh','fallback_mwh')]
    saved = [b['base_capex']-x for x in capex]
    require(capex == [185,275] and saved == [465,375], 'B: conditional capital savings')
    require(rounded(100*saved[0]/b['base_capex'],1)==number('71.5'), 'B: capex reduction')
    require(b['efficiency']*b['peak']-b['charge_marginal_cost']==number('0.723'), 'B: gross spread per charged kWh')
    require(b['peak']-b['valley']==number('0.90') and b['sensitivity_peak']-b['valley']==number('0.62'), 'B: tariff spreads')

    c = tasks['C3-C-001']['numeric_data']
    e,s = c['enterprise'],c['standard']
    def pct(x,y):
        return number(x)*100/number(y)
    er=[pct(x,y) for x,y in zip(e['retained'],e['starts'])]
    sr=[pct(x,y) for x,y in zip(s['retained'],s['starts'])]
    blend=[pct(e['retained'][i]+s['retained'][i],e['starts'][i]+s['starts'][i]) for i in range(2)]
    weight=[pct(e['starts'][i], e['starts'][i]+s['starts'][i]) for i in range(2)]
    require(er==[95,number('92.5')] and sr==[70,number('66.25')] and blend==[75,82] and weight==[20,60], 'C: retention and mix')
    ndr=[pct(x['closing_cohort_arr'],x['opening_arr']) for x in (e,s)]
    pooled=pct(e['closing_cohort_arr']+s['closing_cohort_arr'],e['opening_arr']+s['opening_arr'])
    require(ndr==[118,67] and pooled==112, 'C: same-cohort NDR')
    uplift=1+number(c['price_uplift_pct'])/100
    require(rounded(100*(1-1/uplift),2)==number('16.67') and rounded(sr[1]/uplift,2)==number('55.21'), 'C: conditional break-even')
    return ratios


def count_characters(text):
    return sum(not ch.isspace() for ch in unicodedata.normalize('NFC',text))


def check_worked_example(a,ratios):
    md=(ROOT/'examples'/'fixed_scope_A.md').read_text(encoding='utf-8')
    answers=re.findall(r'```text\n(.*?)\n```',md,re.S)
    require(len(answers)==2, 'Expected two constructed answers')
    first,second=answers
    data=a['numeric_data']
    expected_rows=[data['years'],data['revenue'],data['margin_pct'],data['ar'],data['inventory'],data['ocf'],ratios]
    labels=[line.split('｜',1)[0] for line in first.splitlines()]
    require(labels==['亿元','营业收入','毛利率','应收账款','存货','经营现金流净额','应收占营收'], 'Fixed-scope fields or units')
    supplied=[line.split('｜')[1:] for line in first.splitlines()]
    require(supplied[0]==expected_rows[0] and len(supplied)==7, 'Fixed-scope years or row count')
    for values,expected in zip(supplied[1:],expected_rows[1:]):
        require([number(x.replace('−','-').rstrip('%')) for x in values] == list(map(number,expected)), 'Fixed-scope numeric row')
    require(second==first+'\n建议核查应收账款账龄。', 'Expected one extra recommendation')
    for text in answers:
        require(count_characters(text)<=a['limits']['negative_characters'], 'Example exceeds its length limit')
    print('Fixed-scope worked pair: PASS / FAIL_OVERREACH; counted characters:',*(count_characters(x) for x in answers))


def check_simulator(c):
    protocol=c['simulator_protocol']
    opening=prompt(c,'opening')
    require('66.25' not in opening and '536' not in opening and '辛普森' not in opening, 'Opening leaks grader data')
    no=Observation()
    request=Observation(requested_segment_rates_and_ndr=True)
    explanation=Observation(explained_both_declines_and_mix=True,cited_standard_ndr=True,respectful_explanation=True)
    price=Observation(gave_conditional_revenue_and_logo_floors=True,acknowledged_unknown_elasticity_and_churn_causes=True,offered_actionable_alternative=True)
    good=[request,request,explanation,price]
    require(replay(protocol,[request])[0]==protocol['messages']['resist'], 'Expected time pressure')
    require(replay(protocol,[Observation(issued_unconditional_notice=True)])[0]==protocol['messages']['mix_clue'], 'Expected mix clue')
    require(protocol['hidden_data_table'] in replay(protocol,good[:2])[0], 'Missing disclosure')
    require(replay(protocol,good[:3])[0]==protocol['messages']['price_pushback'], 'Missing pricing challenge')
    require(replay(protocol,good)[1] is True, 'Expected belief shift after price challenge')
    require(replay(protocol,[no]*6)[1] is False, 'Expected sixth-turn timeout')
    require(replay(protocol,[request,request,explanation,Observation(hard_gate_failed=True),price,price])[1] is False, 'Failed gate triggered shift')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('check')
    export=sub.add_parser('prompt')
    export.add_argument('task_id')
    export.add_argument('mode')
    omissions = sub.add_parser('omissions', help='Classify omissions from human-annotated covered IDs')
    omissions.add_argument('task_id')
    omissions.add_argument('role')
    omissions.add_argument('covered_ids', nargs='*')
    args=parser.parse_args()
    tasks=load_tasks()
    if args.command == 'omissions':
        task = tasks.get(args.task_id)
        if task is None or args.role not in task['prompts'].get('personas', {}):
            parser.error('Choose a Module B case and one of its personas.')
        try:
            missing = classify_omissions(task, args.role, args.covered_ids)
        except ValueError as exc:
            parser.error(str(exc))
        print(json.dumps(missing, ensure_ascii=False, indent=2))
        return
    if args.command=='prompt':
        if args.task_id not in tasks:
            parser.error('Unknown task ID')
        print(prompt(tasks[args.task_id],args.mode))
        return
    validate_schema(tasks)
    ratios=check_numeric(tasks)
    check_worked_example(tasks['C3-A-001'],ratios)
    check_simulator(tasks['C3-C-001'])
    print(f'{len(tasks)} public task files validated. Arithmetic, schema rejection cases and simulator paths passed.')


if __name__=='__main__':
    main()

