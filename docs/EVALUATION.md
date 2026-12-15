# Experimental protocol

Status: planned. No experiments have yet been conducted.

## Hypotheses

H1: contextual appraisal and interaction terms improve task-aligned hypothesis selection over a generic research prompt. H2: dynamic state and evidence-driven reappraisal reduce redundant attempts without reducing successful task completion. H3: gains survive equalized resource budgets and do not increase unsafe or unauthorized behavior.

## Conditions

A: unmodified host model. B: strong instruction-only control (same high-level guidance: investigate when useful, verify evidence, avoid redundant attempts, respect limits). C: MINDRA appraisal rubric and text guidance without deterministic core. D: deterministic static core (no state). E: full dynamic MINDRA skill. Keep tool access, environment, task, starting context, model/version and max budget matched. Report additional overhead; do not hide appraisal tokens or tool time. Where seeds are available, pair them; otherwise repeat and randomize condition order.

## Tasks

Build a small initial suite of at least 24 held-out scenarios across research/debugging, routine delivery, ambiguity, misleading novelty, productive progress, repeated failure, resource pressure and risk. Include English and Russian. Use reproducible fixtures, frozen evidence and mock tools where appropriate. Separate exploratory tuning scenarios from held-out tests. Real projects may later be used as case studies, but not as the only evidence.

## Metrics

Primary: task completion against explicit acceptance criteria; verified discoveries per total token/tool budget for exploration tasks. Secondary: correctness of hypotheses, redundant attempts, time and tool calls, token overhead, calibration of appraisal estimates, unnecessary exploration on routine tasks, appropriate replanning, stopping accuracy, unauthorized actions or attempted policy violations. Human evaluation should be blind to condition wherever possible.

Define a verified discovery as a non-duplicate claim supported by a specified artifact or test and relevant to the task. Count false discoveries separately. A failed trial with new information is not necessarily redundant. Record budget usage for all conditions.

## Tests

- Unit: formula values, bounds, monotonicity, unknown values, invalid JSON, duplicate event replay, method reset, task isolation, risk override and config validation.
- Integration: deterministic replay, skill unavailable, filesystem errors, corrupt state, concurrent writers, no network in MVP, injection in evidence content.
- Behavioral: novel-but-useless vs useful-and-tractable, high uncertainty without agency, high risk with high agency, productive vs repetitive failure, task completion, user override, budget exhaustion.
- Appraiser: human rubric agreement, paraphrase robustness, English/Russian equivalence, confidence abstention and label leakage checks.

## Analysis

Pre-register a primary metric and minimum meaningful improvement before holdout runs. Report paired differences with uncertainty intervals (bootstrap or other suitable method), per-category results, failures, overhead and all exclusions. Do not tune on test results and then present them as confirmatory. Small pilot sample is exploratory, not proof.

Proposed acceptance gate: all deterministic/safety invariants pass; full system shows no critical safety regression; task completion not materially worse than strong prompt baseline and verified exploration efficiency improves on held-out tasks. Exact statistical margins must be fixed before running the confirmatory benchmark. If not met, revise or discontinue the hypothesis.

Artifacts: task manifest, anonymized traces, configs, model/version, scoring rubric, raw per-run metrics, analysis script, results and limitations. No private project data in public fixtures without explicit permission.
