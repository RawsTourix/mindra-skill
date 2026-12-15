# Architecture

Status: proposed MVP. MUST/SHOULD/MAY describe intended implementation requirements, not existing capabilities.

```mermaid
flowchart TD
    A[Authorized task and context] --> B[Semantic appraisal]
    B --> V[Schema validation and confidence gate]
    V --> D[Deterministic stimulus engine]
    H[Scoped prior state] --> D
    D --> M[Bounded modulation policy]
    M --> L[Host LLM chooses authorized action]
    L --> O[Observed outcome]
    O --> B
    D --> H
    V -->|Invalid or insufficient evidence| F[Neutral fallback]
    F --> L
```

## Boundaries

1. **Host adapter** selects task ID, checkpoint ID, scope and task constraints. It controls invocation and capabilities.
2. **Appraiser** reads only task-relevant context and emits validated structured estimates with evidence and uncertainty. Initially this is the same host LLM in an explicit appraisal phase.
3. **Engine** is a pure, deterministic, dependency-light Python function. It neither calls the LLM nor executes actions.
4. **State store** persists only scoped numerical state and minimal metadata when the runtime permits it.
5. **Policy** maps effective drive values to bounded strategy guidance. Authorization and resource limits remain outside the motivational score.
6. **Host LLM** chooses and executes authorized actions, or reports blockers. Scores are advisory in skill-only mode.
7. **Observation adapter** records evidence from results; it distinguishes verified results from claims, speculation and missing information.

## Proposed interfaces

- Appraisal request: task_id, checkpoint_id, event_id, event_type, goal, constraints, candidate method (optional), bounded context/evidence references, prior observations.
- Appraisal response: versioned fields defined in [APPRAISAL.md](APPRAISAL.md).
- Pure core: evaluate(appraisal, previous_state, config) -> result containing raw drives, effective drives, next state, diagnostics and policy hints.
- State update: commit accepted state exactly once per scoped event; no writes for invalid inputs or replay.
- Policy output: bounded guidance, rationale IDs, suggested strategy, stop/replan flags and budget ceilings. Never a tool authorization.

## Two deployment tiers

Tier 1: a portable Skill with deterministic scripts; explicit invocation where supported, best-effort instruction-following otherwise. State is session/task scoped by default; loss is reported, not silently invented.

Tier 2: an optional external orchestrator or MCP adapter with explicit pre-task/checkpoint enforcement, durable state and optional separate appraisal model. MCP by itself does not force the host to call it. A wrapper that owns the workflow can enforce an invocation gate.

## Operational constraints

No external service, heavyweight dependency, model weights or network access in MVP. Python 3.10+ and standard library are the proposed initial target. Windows and Linux first; hosted execution is capability-dependent. Stateless fallback must remain usable. All outputs are explainable by public inputs, configuration and version, not hidden model reasoning. See [Skill integration](SKILL_SPEC.md).
