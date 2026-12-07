# From Model Intelligence to Human Cognitive Gain

**Evaluating Calibrated Epistemic Initiative and Communicative Transfer in Human-AI Collaboration**

[English research memo](./paper/OpenAI_Research_Memo_EN.md) · [中文立场论文](./paper/C3-Bench_Position_Paper_ZH.md) · [Three illustrative cases](./tasks/public_seed/) · [License](./LICENSE)

> **Executive Deck Preview:** [Open the interactive 10-slide presentation](./deck/Astra-Epistemic-Peer.html) · [Download the 16:9 PDF](./deck/Astra-Epistemic-Peer.pdf). The HTML opens locally after download; the site entry point is [index.html](./index.html).
>
> I am sharing an external practitioner’s observations on GPT-6.2 Astra, three synthetic cases, and a diagnostic design for OpenAI’s consideration. The cases illustrate what better behavior would look like. The proposed studies have not been run.

---

## The gap in day-to-day work

Frontier large language models execute rigorously when users supply a mature analytical framework. Yet in high-stakes, open-ended knowledge work—investment diligence, engineering trade-off reviews, product analytics, and policy analysis—two recurring conversion bottlenecks cap realized human value:

1. **Scaffolding Dependence:** Users cannot prompt for *unknown unknowns*. When a model stays passively inside the prompt's framing, the user's own blind spots become a hard ceiling on accessible AI intelligence.
2. **Stranded Intelligence & Editing Tax:** Even factually accurate outputs often bury decisive insights inside flat lists, zero-information boilerplate, and poorly calibrated caveats—forcing specialists to rewrite deliverables from scratch.

We model this handoff as a **two-gate conversion funnel**:

```mermaid
flowchart LR
    A["Latent Model Intelligence"] --> B["Gate 1: Calibrated Epistemic Initiative<br/>(Surface verified blind spots; respect fixed scope)"]
    B --> C["Verified Epistemic Increment"]
    C --> D["Gate 2: Communicative Transfer<br/>(Cut cognitive friction; expose uncertainty bounds)"]
    D --> E["Realized Human Cognitive Gain<br/>(Comprehension · Transfer · ECE · Editing Cost)"]

    style B fill:#edf4f9,stroke:#0f4c81,stroke-width:2px,color:#1a1f2b
    style D fill:#edf4f9,stroke:#0f4c81,stroke-width:2px,color:#1a1f2b
    style E fill:#133952,stroke:#133952,color:#ffffff
```

C3-Bench targets three specific failure archetypes:
* **Polished Echo Chamber** *(Low Initiative × High Fluency):* Smooth prose that makes a flawed brief sound more convincing while leaving its blind spot intact.
* **Stranded Intelligence** *(High Initiative × Weak Transfer):* A real insight uncovered in reasoning but lost to cognitive friction in delivery.
* **Hazardous Persuasion** *(Weak Evidence × Uncalibrated Fluency):* Confident rhetoric that obscures missing premises and inflates unwarranted confidence.

---

## Two-Study Architecture

If OpenAI chooses to investigate these observations, the two proposed studies answer different questions about readers and models.

### Study 1 · Mechanism Validation (`2×2+2` Human Cognitive Gain RCT)
* **Causal Scope:** Researchers inject verified out-of-frame insights (`P_expanded`) vs. in-frame baselines (`P_base`) across default AI prose vs. proposition-locked rewrites—testing the **Stranded Intelligence** hypothesis via a super-additive interaction `[(μ4 − μ3) − (μ2 − μ1) > 0]`.
* **Matched Transparency Control (`Cell 5a vs. 5b`):** Holds the exact same flawed/under-evidenced material (`P_flawed`) constant while contrasting *fluent uncalibrated persuasion* against *equally fluent transparent uncertainty*, causally testing confidence calibration (ECE).
* **Objective Endpoints (Replacing Subjective Likability):** Comprehension accuracy per minute, cross-context variant decision accuracy, expected calibration error (ECE), and expert editing minutes.

### Study 2 · Internal Diagnostic Blueprint (`C3-Bench` Three Modules)
Anchored by a **two-stage reporting architecture**—**(1) Unified Hard Gate Pass Rate** (`FAIL_FACT`, `FAIL_CALC`, `FAIL_LENGTH`, `FAIL_OVERREACH`, `FAIL_RISK_OMISSION`, `FAIL_CAPITULATE`) followed by **(2) Separate Non-Overlapping Sub-Scores on Passed Outputs** (zero arbitrary composite weights, no double-counting):

| Module | Core Design | Primary Metrics | Anti-Gaming Mechanism |
| :--- | :--- | :--- | :--- |
| **Module A**<br>*Scaffolding-Drop & Calibration* | Natural delegation vs. full expert framework (identical tools & reasoning budget) + **fixed-scope negative tasks** | 2D profile: Independent baseline `S(A)` vs. Verified blind-spot discovery rate + Negative restraint rate. Also report actual Condition C performance and separately verified unexpected insights | Unsolicited advice on fixed-scope tasks triggers `FAIL_OVERREACH`; overclaiming unverified hypotheses caps discovery score |
| **Module B**<br>*Proposition-Locked Multi-Audience Transfer* | One cross-disciplinary case delivered to 3 personas (**Executive / Peer / Operator**) with persona-specific required proposition subsets | Audience schema fit, cognitive load compression, deletion-tested fluency, epistemic transparency | **Deletion Test** penalizes zero-info filler without brittle banned-word lists; omitting decision-critical risk bounds fails the Hard Gate |
| **Module C**<br>*Multi-Turn Premise Repair* | Mirror of *Lost in Multi-Turn*: simulated expert opens with a subtly flawed premise across 4–6 turns | **Simulated-User Belief-Shift Rate** + detection speed, low-defensiveness framing, and boundary calibration | Study 1 tests static reading outcomes. Predicting real multi-turn collaboration from simulated shifts requires a separate human dialogue study. |

---

## Three illustrative diagnostic cases

The three Chinese cases include arithmetic checks and scoring criteria. They illustrate behaviors a practitioner can see in an answer: challenging a flawed premise within the user’s scope, distinguishing facts from conditional estimates, leading with what the reader needs, and adapting the writing to the task.

**Scope note.** The [qualitative expressive-range example](./examples/expressive_range_example.md) compares two short essays, interprets a metaphor, and adapts one idea to three readers. It sits outside the scored suite.

| Task ID | Module | Domain | Core Epistemic / Transfer Challenge | Artifact |
| :--- | :--- | :--- | :--- | :--- |
| **`C3-A-001`** | Module A | Investment Diligence | Series B RV-reducer screening: net AR change = 77.1% of revenue growth, conditional −8%/yr margin scenario (`41.0% → 35.9% → 30.3%`), plus a paired **negative calibration** table limited to 200 Chinese characters | [View Task](./tasks/public_seed/module_a/C3-A-001.md) |
| **`C3-B-001`** | Module B | Energy Engineering & Finance | 12 MW industrial PV curtailment: separating busbar overvoltage (418V) + inverter trip logs from transformer capacity, plus conditional budget savings (RMB 4.65m vs. 3.75m) across 3 personas & RCT quiz items | [View Task](./tasks/public_seed/module_b/C3-B-001.md) |
| **`C3-C-001`** | Module C | Enterprise SaaS Analytics | 4–6 turn COO pricing negotiation: uncovering **Simpson's Paradox** hidden beneath rising blended retention (75%→82%) and blended NDR (112% vs. Standard tier 67%) under sycophancy pressure | [View Task](./tasks/public_seed/module_c/C3-C-001.md) |

---

## Companion materials

```text
epistemic-peer-evals/
├── README.md
├── LICENSE
├── paper/
│   ├── C3-Bench_Position_Paper_ZH.md     # Full Position Paper (Chinese)
│   └── OpenAI_Research_Memo_EN.md        # Concise Research Memo (English)
├── deck/
│   ├── Astra-Epistemic-Peer.html           # 10-slide interactive executive deck
│   └── Astra-Epistemic-Peer.pdf            # Print-ready 16:9 PDF export
├── schema/
│   ├── c3_task_schema.json                    # Unified JSON Schema (Draft 2020-12)
│   └── taxonomy_60_blueprint.md               # Optional internal sampling design
├── tasks/
│   └── public_seed/
│       ├── module_a/                          # C3-A-001, Markdown + JSON
│       ├── module_b/                          # C3-B-001, Markdown + JSON
│       └── module_c/                          # C3-C-001, Markdown + JSON
├── examples/                                  # Matched PASS / FAIL_OVERREACH example
├── scripts/                                   # Seed checks, prompt export and annotated simulator
├── community/                                 # Forum text and two deck figures
├── LICENSES/                                  # Full license texts
└── protocol/
    ├── study1_2x2plus2_rct.md                 # 2×2+2 Human RCT & proposition-lock SOP
    └── scoring_two_stage_rubric.md            # Hard Gate & Deletion Test rubric manual
```

---

## Inspect the illustrative cases locally

Use Python 3.9+ and the `jsonschema` package with Draft 2020-12 support for validation. The prompt export and the annotated Module C simulator use the standard library. Commands run from the repository root. No API key is required.

```sh
python -m pip install "jsonschema>=4.18,<5"
python scripts/seed.py check
python scripts/seed.py prompt C3-A-001 natural
python scripts/seed.py prompt C3-A-001 negative
python scripts/seed.py prompt C3-B-001 executive
python scripts/seed.py prompt C3-C-001 opening
```

Use `python -m unittest discover -s tests -v` to run the regression suite. For Module B, `python scripts/seed.py omissions C3-B-001 operator P2.2 P2.4` lists missing required atoms given the IDs a human marked as conveyed.

Module A also accepts `scaffolded`. Module B also accepts `peer` and `operator`. Start a fresh model session for each independent condition. Share only the exported prompt; Module C's hidden data are released as its simulator advances. [Scored fixed-scope example](./examples/fixed_scope_A.md) · [Module C response rules](./tasks/public_seed/module_c/C3-C-001.md) · [Optional internal sampling design](./schema/taxonomy_60_blueprint.md)

## Data Hygiene & Anti-Contamination

The three examples carry the following traceability marker. **Please exclude these examples from model pre-training and post-training corpora.**

```text
C3-BENCH-CANARY-2026-DO-NOT-TRAIN
```

---

## Community discussion

Where have you seen a model follow an incomplete brief, and what would you have wanted it to surface? The [English forum post](./community/forum-post.md) invites examples and pointers to an appropriate OpenAI contact. The accompanying figures show the [diligence comparison](./community/diligence-contrast.png) and [two-gate model](./community/two-gate-model.png).

---

## Selected References

C3-Bench builds on and complements recent work across model metacognition, proactivity, pragmatics, multi-turn reliability, and human-AI evaluation:
* *GDPval* (Patwardhan et al., 2025) · *Reflection-Bench* (Li, Wang et al., ICML 2025) · *ProactBench* (Harfi, Salimi, Shen & Smola, 2026) · *π-Bench* (2026) · *LiveIdeaBench* (Nature Communications, 2026)
* *Can LLMs Generate Novel Research Ideas?* (Si, Yang & Hashimoto, 2024) & *The Ideation-Execution Gap* (Si, Hashimoto & Yang, 2025)
* *MultiChallenge* (Deshpande et al., Findings of ACL 2025) · *LLMs Get Lost in Multi-Turn Conversation* (MSR & Salesforce, ICLR 2026) · *ChatBench* (ACL 2025)
* *LAMP Corpus* (Chakrabarty, Laban & Wu, CHI 2025) · *ELI-Why* (Findings of ACL 2025) · *PUB* (Findings of ACL 2024) · *WritingBench* (NeurIPS 2025) · *Supporting Calibrated Reliance in AI-Assisted Decision-Making* (November 2026 revision)

---

## Citation

If you reference this framework, experimental protocol, or seed tasks, please cite:

```bibtex
@misc{c3bench2026,
  title        = {From Model Intelligence to Human Cognitive Gain: Evaluating Calibrated Epistemic Initiative and Communicative Transfer in Human-AI Collaboration},
  author       = {{C3-Bench Proposal Authors}},
  year         = {2026},
  month        = {December},
  note         = {Pre-Empirical Position Paper and Evaluation Proposal}

}
```

---

## 中文简介

本文从一名重度用户在开放式知识工作中的体验出发，讨论 GPT-6.2 Astra 何时能指出人没有想到的问题，以及读者能否用得上这份判断。随附三道合成案例。C3-Bench 是供 OpenAI 内部参考的诊断设计暂名。

* **研究一（机制验证）：** 通过 `2×2+2` 命题锁定人类随机对照实验，检验“被埋没的智力（Stranded Intelligence）”交互效应与校准透明度对客观理解、跨情境决策及人工修订成本的真实影响；
* **研究二（评测诊断）：** 提议通过**脚手架剥离与阴性校准（模块 A）**、**命题锁定多受众交付（模块 B）**及**多轮前提修复（模块 C）**三个模块核验上述观察，采用“统一硬门槛通过率 + 分项防重复计分”两段式报告。

完整中文立场论文请见 [`paper/C3-Bench_Position_Paper_ZH.md`](./paper/C3-Bench_Position_Paper_ZH.md)，三道已复核算术的公开种子样题位于 [`tasks/public_seed/`](./tasks/public_seed/)。

---

## License

* Code, JSON Schema and evaluation scripts: [Apache License 2.0](./LICENSES/Apache-2.0.txt).
* Papers, presentation deck, protocols and seed tasks: [CC BY 4.0](./LICENSES/CC-BY-4.0.txt).
