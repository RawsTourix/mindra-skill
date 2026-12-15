# Design decisions and open questions

Status: proposed baseline, subject to maintainer review. Not a record of experimentally established findings.

| ID | Proposed choice | Rationale / tradeoff |
|---|---|---|
| D01 | Skill-first, not full cognitive architecture | Low cost and reuse of existing LLMs; weaker control |
| D02 | Same host LLM for initial appraisal | No extra inference service; possible correlated errors |
| D03 | Deterministic Python core | Inspectable interactions and replay; semantics still estimated |
| D04 | CPM-inspired features, Silvia/expectancy-value interactions, Psi-inspired state | Minimal synthesis; not faithful reproduction of any theory |
| D05 | Task-scoped state, event-driven EMA | Simple portable continuity; no global drives or physiological dynamics |
| D06 | Risk separate from utility; hard permissions outside scores | Prevent compensatory scores from enabling unsafe actions |
| D07 | Conservative neutral fallback for insufficient confidence | Avoid false precision; may reduce module coverage |
| D08 | Equal-budget prompt baseline and ablations | Separate value of math/state from ordinary prompting |
| D09 | English public documentation | Accessibility; Russian-language evaluation retained |
| D10 | No training, MCP or infrastructure until evidence justifies them | Reduce complexity and avoid premature engineering |

## Open research questions

- Are appraisal categories reliably separable and reproducible across models and languages?
- Which interactions outperform a strong direct prompt, if any?
- Does the progress multiplier discourage legitimate long-horizon work?
- How should uncertainty and information gain be measured separately?
- How should task and method state be represented when multiple hypotheses coexist?
- What checkpoint frequency balances responsiveness and overhead?
- Which state persistence facilities are available in actual target hosts?
- Does a compact independent model improve calibration enough to justify cost?
- What exact effect size and non-inferiority margin should the confirmatory experiment use?

## Change control

Before implementation, review and freeze schema, default config, policy and primary benchmark metrics. Changes to formulas, thresholds, semantics or state migrations require a version bump, updated fixtures and a reason. Keep experimental variants separate from default settings. No license choice is made in this documentation milestone; maintainers should choose one before distributing code.
