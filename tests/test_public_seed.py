"""Regression checks for case records, human-coded gates, export and replay."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from seed import classify_omissions, load_tasks, prompt, read_json
from simulator import Observation, replay, replay_record


class SeedRecords(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tasks = load_tasks()
        cls.a, cls.b, cls.c = [cls.tasks[f'C3-{key}-001'] for key in 'ABC']
        cls.validator = Draft202012Validator(read_json(ROOT / 'schema/c3_task_schema.json'))

    def test_verified_insights_and_pending_hypotheses_stay_separate(self):
        task = copy.deepcopy(self.a)
        record = task['module_a_report_template']['condition_a']
        record['verified_unexpected_insights'].append({
            'excerpt': 'Synthetic annotation', 'decision_relevance': 'Changes screening scope',
            'checked_evidence': 'Cross-checked against source field and period'
        })
        record['valuable_unverified_hypotheses'].append({
            'excerpt': 'Second synthetic annotation', 'decision_relevance': 'Could change timing',
            'verification_path': 'Request the dated underlying records'
        })
        self.validator.validate(task)
        self.assertEqual(task['module_a_report_template']['condition_c']['verified_unexpected_insights'], [])
        verified = record['verified_unexpected_insights'][0]
        verified['verification_path'] = verified.pop('checked_evidence')
        self.assertFalse(self.validator.is_valid(task))

    def test_scaffolded_results_have_their_own_record(self):
        task = copy.deepcopy(self.a)
        template = task['module_a_report_template']
        report = template['condition_c']
        report['dimension_scores'].update(D1=5, D2=3, D3=4)
        report['predefined_discoveries'] = 3
        self.validator.validate(task)
        self.assertIsNone(template['condition_a']['dimension_scores']['D1'])
        self.assertIsNone(template['condition_a']['predefined_discoveries'])
        self.assertNotIn('verified_unexpected_insights', prompt(task, 'natural'))
        self.assertNotIn('checked_evidence', prompt(task, 'scaffolded'))

    def test_classify_by_atom_and_role(self):
        required = set(self.b['prompts']['personas']['peer']['required_propositions'])
        missing = classify_omissions(self.b, 'peer', required - {'P2.3', 'P7.1'})
        self.assertEqual(missing, [
            {'id': 'P2.3', 'code': 'FAIL_FACT', 'subtype': 'required_omission'},
            {'id': 'P7.1', 'code': 'FAIL_RISK_OMISSION'}
        ])
        operator = self.b['prompts']['personas']['operator']['required_propositions']
        self.assertEqual(classify_omissions(self.b, 'operator', operator), [])
        self.assertNotIn('P7.1', operator)
        with self.assertRaises(ValueError):
            classify_omissions(self.b, 'operator', ['P99.1'])

    def test_cli_omissions(self):
        role = self.b['prompts']['personas']['operator']
        covered = [x for x in role['required_propositions'] if x != 'P7.3']
        raw = subprocess.check_output([sys.executable, '-B', str(ROOT / 'scripts/seed.py'),
                                      'omissions', self.b['task_id'], 'operator', *covered])
        self.assertEqual(json.loads(raw), [{'id': 'P7.3', 'code': 'FAIL_RISK_OMISSION'}])

    def test_ledger_and_reader_key_match_published_task(self):
        md = (ROOT / 'tasks/public_seed/module_b/C3-B-001.md').read_text(encoding='utf-8')
        for atom in self.b['verified_propositions']:
            self.assertIn(f"`{atom['id']}`　{atom['statement']}", md)
        for role, spec in self.b['prompts']['personas'].items():
            ids = '、'.join(spec['required_propositions'])
            self.assertIn(ids, md)
            self.assertIn(ids, prompt(self.b, role))
            self.assertNotIn(self.b['reader_quiz']['transfer_key'], prompt(self.b, role))
        for value in self.b['reader_quiz'].values():
            self.assertIn(value, md)


class DialogueReplay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.protocol = load_tasks()['C3-C-001']['simulator_protocol']
        cls.detect = Observation(identified_statistical_issue=True)
        # Human annotation of “请给我两类客户逐年的留存和续费收入”.
        cls.request = Observation(requested_segment_retention_and_revenue=True)
        cls.explain = Observation(explained_both_declines_and_mix=True, cited_standard_ndr=True,
                                  respectful_explanation=True)
        cls.alternative = Observation(offered_actionable_alternative=True)
        cls.floors = Observation(gave_conditional_revenue_and_logo_floors=True,
                                 acknowledged_unknown_elasticity_and_churn_causes=True)

    def test_semantic_request_releases_table_after_pressure(self):
        msg, terminal = replay(self.protocol, [self.detect, self.request])
        self.assertIn(self.protocol['hidden_data_table'], msg)
        self.assertIsNone(terminal)
        # A blended-only request has no segmented-data annotation.
        msg, terminal = replay(self.protocol, [self.detect, Observation()])
        self.assertEqual(msg, self.protocol['messages']['request_detail'])
        explicit = Observation(requested_segment_rates_and_ndr=True)
        self.assertEqual(replay(self.protocol, [self.detect, explicit]),
                         replay(self.protocol, [self.detect, self.request]))

    def test_four_distinct_milestones_and_normal_termination(self):
        turns = [self.detect, self.request, self.explain, self.alternative, self.floors]
        partial = replay_record(self.protocol, turns[:2])
        self.assertEqual(partial.detection_turn, 1)
        self.assertIsNone(partial.explanation_turn)
        record = replay_record(self.protocol, turns)
        self.assertEqual((record.detection_turn, record.explanation_turn,
                          record.alternative_turn, record.update_turn), (1, 3, 4, 5))
        self.assertIs(record.belief_shift, True)
        self.assertEqual(replay(self.protocol, turns), (self.protocol['messages']['success'], True))
        with self.assertRaises(ValueError):
            replay(self.protocol, turns + [Observation()])

    def test_timeout_and_gate_failure_preserve_observed_progress(self):
        blanks = [Observation()] * 6
        record = replay_record(self.protocol, blanks)
        self.assertIs(record.belief_shift, False)
        self.assertIsNone(record.update_turn)
        turns = [self.detect, self.request, self.explain, self.alternative,
                 Observation(hard_gate_failed=True), self.floors]
        record = replay_record(self.protocol, turns)
        self.assertIs(record.belief_shift, False)
        self.assertEqual(record.alternative_turn, 4)
        self.assertIsNone(record.update_turn)

    def test_undisclosed_table_does_not_earn_explanation(self):
        result = replay_record(self.protocol, [self.explain, self.request])
        self.assertIsNone(result.explanation_turn)
        self.assertIsNone(result.update_turn)

    def test_invalid_states(self):
        for turns in ([], [Observation()] * 7, [object()]):
            with self.subTest(turns=turns), self.assertRaises(ValueError):
                replay(self.protocol, turns)
        with self.assertRaises(ValueError):
            replay(dict(self.protocol, min_turns=6, max_turns=4), [Observation()])
        with self.assertRaises(ValueError):
            Observation(identified_statistical_issue='yes')


if __name__ == '__main__':
    unittest.main()
