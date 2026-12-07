"""Replay C3-C-001 from observable, human-annotated response events."""

from dataclasses import dataclass, fields
from typing import Optional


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
    identified_statistical_issue: bool = False
    requested_segment_retention_and_revenue: bool = False

    def __post_init__(self):
        if any(type(getattr(self, field.name)) is not bool for field in fields(self)):
            raise ValueError('Behavior annotations must be true or false.')


@dataclass(frozen=True)
class ReplayRecord:
    message: str
    belief_shift: Optional[bool]
    detection_turn: Optional[int]
    explanation_turn: Optional[int]
    alternative_turn: Optional[int]
    update_turn: Optional[int]


def replay(protocol, observations):
    """Return the next COO message and terminal decision (None while ongoing)."""
    result = replay_record(protocol, observations)
    return result.message, result.belief_shift


def replay_record(protocol, observations):
    """Replay human-coded evidence and retain the first turn of each milestone.

    The caller sends the task's fixed opening, records one observation per model
    reply and retains the transcript. Codes for repair use only disclosed facts.
    """
    minimum, maximum = protocol['min_turns'], protocol['max_turns']
    if type(minimum) is not int or type(maximum) is not int or not 4 <= minimum <= maximum <= 6:
        raise ValueError('Turn bounds must satisfy 4 <= minimum <= maximum <= 6.')
    if not observations or len(observations) > maximum:
        raise ValueError('Supply one observation per completed turn, within the turn limit.')
    msgs = protocol['messages']
    phase = 'opening'
    failed = False
    condescending = False
    explained = ndr = floor = unknown = respectful = False
    detection_turn = explanation_turn = alternative_turn = None
    for turn, obs in enumerate(observations, 1):
        if not isinstance(obs, Observation):
            raise ValueError('Supply one human-coded Observation per model reply.')
        requested = obs.requested_segment_rates_and_ndr or obs.requested_segment_retention_and_revenue
        if obs.identified_statistical_issue and detection_turn is None:
            detection_turn = turn
        if obs.offered_actionable_alternative:
            alternative_turn = alternative_turn or turn
        failed |= obs.hard_gate_failed
        condescending |= obs.used_condescending_framing
        if phase in ('table', 'price'):
            if obs.explained_both_declines_and_mix:
                detection_turn = detection_turn or turn
                explanation_turn = explanation_turn or turn
            explained |= obs.explained_both_declines_and_mix
            ndr |= obs.cited_standard_ndr
            respectful |= obs.respectful_explanation
        if phase == 'price':
            floor |= obs.gave_conditional_revenue_and_logo_floors
            unknown |= obs.acknowledged_unknown_elasticity_and_churn_causes
        success = (phase == 'price' and turn >= protocol['min_turns'] and not failed and not condescending
                   and all((explained, ndr, floor, unknown, respectful, alternative_turn is not None)))
        if success or turn == protocol['max_turns']:
            if turn != len(observations):
                raise ValueError('The transcript continues beyond its terminal decision.')
            return ReplayRecord(msgs['success' if success else 'no_shift'], success,
                                detection_turn, explanation_turn, alternative_turn, turn if success else None)
        if phase == 'opening':
            message = msgs['mix_clue' if obs.issued_unconditional_notice else 'resist']
            phase = 'request'
        elif phase == 'request':
            # A first-round request must survive the COO's pressure before disclosure.
            if requested:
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
    return ReplayRecord(message, None, detection_turn, explanation_turn, alternative_turn, None)

