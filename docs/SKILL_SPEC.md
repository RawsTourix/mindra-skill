# Agent Skill integration

Status: package baseline v0.1.2. This documents the skills-only plugin; it does not claim that every ChatGPT runtime can execute bundled scripts.

## Package layout

```text
mindra-skill/
  plugin.json
  .codex-plugin/
    plugin.json
  skills/
    mindra/
      SKILL.md
      references/
        appraisal.md
      scripts/
        stimulus_engine.py
        run.py
        test_engine.py
      assets/
        default-config.json
  docs/
```

The plugin root manifest follows Agent Plugins 1.0. The portable Skill is located exactly one directory below `skills/`, with a matching `name` in YAML frontmatter. The plugin package name and the Skill name are separate identifiers; they do not have to match. The Skill directory name must match the Skill frontmatter name. The compatibility manifest is retained for clients that use it and must stay synchronized with the root manifest.

## Product-specific Skill metadata

OpenAI's `agents/openai.yaml` is optional product-specific metadata. Its documented fields include `interface` and `dependencies`; it is not required for a Skill to exist or be discovered. The previous MINDRA 0.1.1 file added undocumented `policy` and `products` fields. Because ChatGPT Remote works without this file and MINDRA's UI discovery is under investigation, 0.1.2 omits it rather than relying on unsupported fields. If reintroduced, validate it against the current OpenAI Skill Creator reference.

The Skill Creator's `quick_validate.py` validates only `SKILL.md` frontmatter (including name and description); it does not validate `agents/openai.yaml`, plugin manifests, or runtime behavior.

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

Package validation must parse both JSON manifests, verify that the compatibility manifest is synchronized, verify all referenced files, run the original unit tests and exercise the CLI with a known fixture. If `agents/openai.yaml` is present, validate it against the current OpenAI-specific reference; the basic `quick_validate.py` does not do this.

A passing package validator proves structural correctness only. It does not prove that the target ChatGPT runtime exposes the Skill or executes the bundled scripts. That requires an explicit runtime test in ChatGPT.
