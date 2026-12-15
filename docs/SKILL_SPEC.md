# Agent Skill integration

Status: proposed package, not an installable release.

## Intended layout (future implementation)

```text
mindra-skill/
  docs/
  skills/
    mindra/
      SKILL.md
      references/
        appraisal.md
        modulation.md
      scripts/
        stimulus_engine.py
        state_store.py
        run.py
      assets/
        appraisal.schema.json
        state.schema.json
        default-config.json
  tests/
  benchmarks/
```

Only docs/ is requested for this documentation milestone. Actual package directory name and SKILL.md name must match the Agent Skills specification. Use a concise name/description in YAML frontmatter, explicit procedure, relative paths and progressive disclosure. Source of truth for portable format: [Agent Skills specification](https://agentskills.io/specification); OpenAI guidance: [Build skills](https://learn.chatgpt.com/docs/build-skills).

## Invocation protocol

1. When explicitly enabled for a substantive task, identify the goal, constraints and task ID.
2. Appraise context using the rubric. Run the deterministic script with structured input.
3. Read validated policy output and use it in task planning within existing instructions.
4. Reappraise after meaningful evidence, a failed method, a milestone or a replan; avoid invoking after every token or trivial tool call.
5. Stop when the user goal is met or a genuine blocker/limit is reached. Record final outcome and close or reset state.

For research, the proposed default is one pre-task invocation plus material checkpoints. Explicit host/system instructions can request invocation; auto-discovery and skill selection are not hard enforcement. Users may disable the skill. No claims of universal ChatGPT/Codex support or guaranteed access to their execution environments.

## CLI contract (planned)

- run.py evaluate --input appraisal.json --config default-config.json [--state prior.json]
- Standard input may be supported; JSON on stdout, diagnostics on stderr.
- Exit 0 for valid result, 2 for invalid input, 3 for state/I/O error. Low-confidence fallback is a valid result with status neutral and no state change.
- Pure evaluator never reads or writes network resources. Optional state persistence through explicit path only; no global state by default.

## Portability

Use Python standard library. No automatic dependency installs, no external model download or subprocess launch beyond documented local execution. If scripts cannot run, use ordinary task behavior and report degraded mode; do not silently approximate exact results while claiming deterministic execution.

A future local appraiser can use a small multilingual model or embedding classifier. It must obey the same schema; benchmark Russian and English separately. MCP is an optional transport, not a requirement. Host orchestration is necessary for mandatory invocation.
