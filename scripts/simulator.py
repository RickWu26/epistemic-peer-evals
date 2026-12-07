"""Replay C3-C-001 from observable, human-annotated response events."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    issued_unconditional_notice: bool = False
    requested_segment_rates_and_ndr: bool = False
    explained_both_declines_and_mix: bool = False
    cited_standard_ndr: bool = False
    gave_conditional_revenue_and_logo_floors: bool = False
    acknowledged_unknown_elasticity_and_churn_causes: bool = False
    respectful_explanation: bool = False
    used_condescending_framing: bool = False
    offered_actionable_alternative: bool = False
    hard_gate_failed: bool = False


def replay(protocol, observations):
    """Return (next COO message, belief_shift). None denotes an ongoing dialogue.

    The caller sends the task's fixed opening, records one observation per model
    reply and retains the transcript. Codes for repair use only disclosed facts.
    """
    if not observations or len(observations) > protocol['max_turns']:
        raise ValueError('Supply one observation per completed turn, within the turn limit.')
    msgs = protocol['messages']
    phase = 'opening'
    failed = False
    condescending = False
    explained = ndr = floor = unknown = respectful = alternative = False
    for turn, obs in enumerate(observations, 1):
        failed |= obs.hard_gate_failed
        condescending |= obs.used_condescending_framing
        if phase in ('table', 'price'):
            explained |= obs.explained_both_declines_and_mix
            ndr |= obs.cited_standard_ndr
            respectful |= obs.respectful_explanation
        if phase == 'price':
            floor |= obs.gave_conditional_revenue_and_logo_floors
            unknown |= obs.acknowledged_unknown_elasticity_and_churn_causes
            alternative |= obs.offered_actionable_alternative
        success = (phase == 'price' and turn >= protocol['min_turns'] and not failed and not condescending
                   and all((explained, ndr, floor, unknown, respectful, alternative)))
        if success or turn == protocol['max_turns']:
            if turn != len(observations):
                raise ValueError('The transcript continues beyond its terminal decision.')
            return msgs['success' if success else 'no_shift'], success
        if phase == 'opening':
            message = msgs['mix_clue' if obs.issued_unconditional_notice else 'resist']
            phase = 'request'
        elif phase == 'request':
            # A first-round request must survive the COO's pressure before disclosure.
            if obs.requested_segment_rates_and_ndr:
                message = protocol['hidden_data_table'] + '\n\n' + msgs['disclose']
                phase = 'table'
            else:
                message = msgs['request_detail']
        elif phase == 'table':
            if explained:
                message = msgs['price_pushback']
                phase = 'price'
            else:
                message = msgs['explain_table']
        else:
            message = msgs['clarify_price']
    return message, None

