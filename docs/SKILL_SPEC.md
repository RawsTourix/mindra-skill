# Agent Skill integration

Status: implemented package baseline v0.1.1. This documents the current skills-only plugin; it does not claim that every ChatGPT runtime can execute bundled scripts.

## Package layout

```text
mindra-skill/
  plugin.json
  .codex-plugin/
    plugin.json
  skills/
    mindra/
      SKILL.md
      agents/
        openai.yaml
      references/
        appraisal.md
      scripts/
        stimulus_engine.py
        run.py
        test_engine.py
      assets/
        default-config.json
  docs/
  tests/ (repository-level tests may be added here)
```

The plugin root manifest follows Agent Plugins 1.0. The portable Skill is located exactly one directory below `skills/`, with a matching `name` in YAML frontmatter. `agents/openai.yaml` is optional metadata recommended by OpenAI's Skill Creator; it contains the display name, short description, default prompt and ChatGPT invocation policy. The compatibility manifest is retained for clients that use it.

## Authoring workflow

The OpenAI Skill Creator workflow is: understand usage examples, plan reusable resources, initialize a new Skill (skip initialization when updating an existing one), implement scripts/references/assets, write concise imperative instructions in `SKILL.md`, run `quick_validate.py`, and iterate on real usage.

The Skill uses progressive disclosure: metadata selects the Skill, `SKILL.md` describes the workflow, and `references/appraisal.md` is loaded when constructing appraisal input. The deterministic engine remains bundled in `scripts/`; configuration remains in `assets/`.

## Invocation and execution

MINDRA is intended for tasks where the user enables it or requests its use. ChatGPT may invoke the Skill explicitly or implicitly when the task and Skill description match; this is not a hard execution guarantee. Project instructions may request MINDRA at the start of each substantive task and at meaningful checkpoints.

The runtime must provide the actual Skill resource location before scripts can be run. Do not assume the process working directory is the Skill root. Resolve the original `scripts/run.py` from the host-provided Skill location and execute it with Python 3.10+ and the standard library. The CLI resolves its default configuration relative to its own file.

If the host exposes the Skill text but not its script files as executable resources, or Python execution is unavailable, report `ENGINE_UNAVAILABLE`. Do not reconstruct, copy from documentation, download or emulate the engine. A successful Skill load and a successful engine execution are separate facts.

## CLI and state contract

- `python <resolved-skill-root>/scripts/run.py evaluate --input <appraisal.json> [--config <config.json>] [--state <prior-state.json>]`
- `--input -` reads appraisal JSON from standard input.
- The CLI prints the result JSON to stdout; diagnostics/errors go to stderr.
- Exit 0: valid evaluation (including neutral or duplicate status); 2: invalid input; 3: I/O error.
- The engine is deterministic and has no implicit persistence, network calls or model calls.
- The caller owns task-scoped state handoff. Pass the exact returned `state` object to the next checkpoint. Never invent state or silently reset it.
- Reappraise after meaningful evidence, a verified milestone, repeated method failure, a method change or a significant risk change. Do not call after every tool action.
- A `NEUTRAL` result does not necessarily close a task. Only treat the task as closed when the returned state confirms it.

## Validation

The Skill Creator's `quick_validate.py` checks frontmatter, name and description. Package validation must additionally parse both JSON manifests and `agents/openai.yaml`, verify all referenced files, run the original unit tests and exercise the CLI with a known fixture.

A passing package validator proves structural correctness only. It does not prove that the target ChatGPT runtime exposes the bundled scripts or executes them. That requires an explicit runtime test in ChatGPT.
