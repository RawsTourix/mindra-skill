# Implementation roadmap

All stages are planned; no delivery dates or performance claims.

| Stage | Deliverable | Exit gate |
|---|---|---|
| M0 | Research documentation | Consistent scope, references, equations, interfaces and experimental plan |
| M1 | Pure Python deterministic engine | Unit tests for valid/invalid inputs, formulas and bounded state; reproducible CLI |
| M2 | Appraisal rubric and sample corpus | Versioned schema, labeled English/Russian examples, neutral fallback and human review |
| M3 | Portable skill | Explicit invocation, verified script execution, scoped state and documented limitations in at least one host |
| M4 | Behavioral pilot | Matched baselines, trace capture and transparent null/negative findings |
| M5 | Calibration and ablations | Freeze configuration, validate on held-out tasks, decide whether benefits justify complexity |
| M6 (optional) | Independent analyzer | Compare prompted small LLM, embedding classifier and current host appraisal; no training unless evidence warrants it |
| M7 (optional) | MCP/orchestrator | Explicit integration contract, authorization and privacy review, durable storage and invocation gates where supported |

M1-M3 are the minimal usable research prototype. No model training, remote service or full cognitive architecture is prerequisite. Prioritize a correct simple core over expanding the number of stimuli. If M4 shows no benefit beyond prompting, do not automatically add models or infrastructure: diagnose and reconsider.

Future research: split coping and agency, model uncertainty/expected information gain, action ranking, method-specific learning progress, multi-timescale state, calibration and transfer across model families. Each requires an explicit hypothesis and evaluation.
