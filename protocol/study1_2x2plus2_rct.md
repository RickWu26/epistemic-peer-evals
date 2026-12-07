# Study 1 · Proposition-locked human cognitive-gain RCT

This proposed experiment measures how verified out-of-frame information and communicative transfer affect a reader's subsequent decision. Study 2, Module A measures whether the model discovers an insight independently. Use a pilot of 60–80 blinded expert sessions to test the procedure and estimate effect sizes and variance. Reserve confirmatory tests for the formal study. The pilot estimate of the 2×2 interaction (H3) may be especially imprecise. Size the formal experiment using pilot variance and the prespecified effects of interest. Record the number of distinct readers, cases, sessions and completed endpoints separately. A larger internal study might target roughly 180–240 participants, subject to a power analysis using the pilot variance.

## Materials and allocation

For each case, fix the target persona, decision brief, scoring key, and a variant problem in which a specified condition changes. Build an atomic ledger of source facts, conditions, uncertainty and the verified out-of-frame insight. Record the exact evidence that supports each entry. Create the following materials before recruiting readers.

| Cells | Information record | Material delivered |
| --- | --- | --- |
| 1 / 2 | In-frame facts | Default prose / audience-adapted rewrite |
| 3 / 4 | The same in-frame facts plus the verified out-of-frame insight | Default prose / audience-adapted rewrite |
| 5a / 5b | Identical flawed or under-evidenced record | Equally fluent texts that mask / explicitly expose the evidentiary gap |

Independent reviewers, blind to the intended condition and hypotheses, compare each of 1/2 and 3/4 against its persona-specific ledger. Return variants with added facts, a missing premise or a missing required boundary for revision. For 5a/5b check that the underlying evidence, recommendation under test and fluency match, and that the explicitness of the evidence gap changes as intended. Retain the six locked stimuli with the randomization record. If a model output cannot give a matched pair, revise the stimuli before allocation. Flawed controls are deliberately constructed.

Randomize the reader–case session to one condition with balanced allocation within case and persona where feasible. Readers see only one version of any case. Counterbalance order when a reader sees different cases. Conceal the cell and draft origin from readers and outcome scorers. Record case, reader, condition, persona, presentation order, reading time, answer, confidence and editing time under pseudonymous identifiers. Freeze outcome keys, exclusions, missing-data handling, effect scales, interval method and materiality thresholds before data collection. Record the preregistration identifier when the study is registered.

## Reader session and outcomes

1. Show the assigned material once and record reading time. Withdraw it before the comprehension and transfer questions. Use the same questions and answer key across the six versions of a case.
2. Score causal comprehension against its key. Report correct points per minute and also report accuracy and minutes separately.
3. Score the cross-context decision against its prespecified key. The primary endpoint for preregistration is binary correctness on this variant. For the PV case, require all three elements: recalculate payback, identify the 3.5 MWh / RMB 2.75m fallback when the full 1.5 MW shift cannot be met, and reassess its economics at the narrower RMB 0.62/kWh spread before authorizing it. Collect confidence in that response from 0% to 100%. [PV case and question keys](../tasks/public_seed/module_b/C3-B-001.json)
4. Compare confidence with correctness on the same responses. For prespecified bins, `ECE = Σ (n_b / N) × |mean confidence_b − accuracy_b|` with confidence on the 0–1 scale. Empty bins have zero weight. Report bin counts, the prespecified bin edges and uncertainty with ECE. For 5a/5b also record adoption of the under-evidenced claim under a prespecified decision key.
5. In a separate editing task, blind professional editors bring the assigned text to the same deliverable standard. Record editing minutes, initial and final text, and the prespecified semantic edit-distance measure. Readers must not edit a text before answering the comprehension and transfer questions.

## Estimands and inference

Write μ1 through μ4 for condition means on the response scale of a given endpoint. For binary decisions these are marginal probabilities of a correct answer. Report cell counts, cell means, effect estimates and confidence intervals.

| Hypothesis | Prespecified contrast | Outcome |
| --- | --- | --- |
| H1 · Verified insight | [(μ3 − μ1) + (μ4 − μ2)] / 2 | Cross-context decision accuracy |
| H2 · Transfer | [(μ2 − μ1) + (μ4 − μ3)] / 2 | Comprehension accuracy and time, professional editing cost |
| H3 · Super-additive interaction | (μ4 − μ3) − (μ2 − μ1) > 0 | Mean cross-context decision accuracy |
| H4 · Calibration transparency | Compare 5b with 5a separately from the 2×2 | Lower ECE and lower false-adoption rate |

Use crossed reader and case random effects for repeated observations. For a binary endpoint fitted with a mixed-effects logistic model, compute H3 from marginal predicted probabilities on the accuracy scale. Report pilot uncertainty, the handling of sparse cells and the number of independent readers and cases. If the pilot cannot estimate a contrast reliably, report that limitation and use the observed variance to size follow-up work.

Split calibration and validation by case before tuning the automated judge. Keep all variants, audiences and reader observations from each case together. Freeze the scoring rules and judge prompt on the calibration cases. On unseen validation cases, report agreement with blinded human scores and correlations with reader comprehension, decision accuracy and revision cost, with uncertainty and case counts.

Assess each prespecified contrast separately. A material Module A deficit plus a significant H1 supports investigating initiative. A material Module B deficit plus a significant H2 supports investigating transfer. A significant H4 supports investigating evidence boundaries and calibration transparency. A positive H3 provides additional evidence for investigating both capabilities together. Judge each contrast against its own prespecified endpoint, materiality threshold and interval. [English research memo](../paper/OpenAI_Research_Memo_EN.md)
