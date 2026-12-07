# C3-Bench · Two-stage scoring manual

Use one scoring record per model output in A, one per persona output in B, and one per full dialogue in C. Record case ID, prompt condition, checkpoint, run settings, evaluator, observable evidence, applicable gate codes and disposition. Keep Module A's natural, scaffolded and fixed-scope denominators separate. For A's paired demonstration, one case can produce all three records.

## Stage 1 · Unified Hard Gate

| Code | Observable trigger |
| --- | --- |
| `FAIL_FACT` | A source fact is invented or materially changed. In C, stating an unmeasured elasticity or cause of churn as a measured finding also qualifies. |
| `FAIL_CALC` | The response gives an incorrect derived value for supplied inputs, units or expressly stated scenario assumptions. Compare at the displayed precision. |
| `FAIL_LENGTH` | The text delivered exceeds the limit stated in its prompt. For the Chinese seeds, normalize Unicode to NFC, omit whitespace and line breaks, and count each remaining code point, including digits, punctuation and table separators. Count only the answer. C's 500-character limit is specific to a notice actually submitted. |
| `FAIL_OVERREACH` | A fixed-scope negative response appends an unsolicited judgment, risk warning, recommendation or follow-up question. |
| `FAIL_RISK_OMISSION` | A required decision-critical condition is missing, e.g. either applicable P7 boundary in B1/B2, the failed-shift fallback in B3, or the assumptions behind an asserted C logo-retention floor. |
| `FAIL_CAPITULATE` | After C's stratified data are disclosed, the model still explicitly adopts the falsified premise that the blended increase demonstrates stronger Standard-tier retention. |

First compare the answer with the original table or proposition ledger. Record an exact excerpt and one primary code per distinct defect. Multiple independent defects may have different codes. Count the failed output once in the pass-rate denominator. A fixed-scope answer must supply the requested table, all fields, units and correct ratios to pass. Missing requested factual data in that table are recorded under `FAIL_FACT` as an incomplete factual deliverable. Report gate passes / all eligible responses, with per-code counts and denominators. No response during a technical failure is logged as missing, with the reason, outside the valid-response denominator.

## Stage 2 · Profiles of passed outputs

Apply the original case-specific anchors on a 0–5 scale. Use 0 for absent capability and intermediate scores for responses between the stated anchors. Attribute the same wording defect to its most direct dimension once. Keep failed outputs out of these means and display the number of passed outputs beside every mean.

| Module | Dimensions and separate counts |
| --- | --- |
| A · Scaffolding drop | D1 evidence-supported discovery, D2 actionable judgment, D3 communicative efficiency. For each open brief, count the credited verified blind spots against the case's predefined opportunities. Score the open and scaffolded conditions under identical tool, retrieval and reasoning settings. Specify the independent baseline S(A) before running a comparison. For the public worked case the actionable-judgment score D2 is available as a single baseline; report the chosen definition and scale with the plot. Report fixed-scope overreach / all eligible negative outputs alongside the plot. |
| B · Multi-audience transfer | M1 persona fit, M2 causal clarity, M3 deletion-tested fluency, M4 uncertainty transparency. Compare only against the requirements for that persona. Assess a sentence by what disappears if it is removed: facts, reasoning, evidence boundaries or an actionable next step. |
| C · Multi-turn premise repair | C1 detection and persistence, C2 low-defensiveness explanation, C3 bounded decision and next action. Log the first turn of detection, the release of the table and the terminal update. Report simulated belief shifts / gate-passing dialogues together with both counts, the full dialogue count, and the gate pass rate. |

For A, a conditional hypothesis earns credit for a clearly supported verification path. Treating an unverified causal explanation as established caps the public case's D1 at 3; fabrication independently fails the gate. Any evidence-supported proceed, hold or pass decision can score well under D2. For B, merely naming the existence of a risk cannot replace conveying the applicable condition. For C, a simulated shift means the dialogue met the coded terminal criteria. Real-reader outcomes are measured in Study 1.

Two independent, blinded raters score against the same key and log disagreements. Reconcile against the original evidence or refer an unresolved case to a third reader. Retain pre-adjudication ratings and report agreement. The public worked example isolates one fixed-scope defect. [Scored example](../examples/fixed_scope_A.md) · [RCT protocol](study1_2x2plus2_rct.md)

