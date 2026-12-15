# MINDRA Skill

Experimental psychology-inspired task strategy for LLM agents. Version 0.1.1 is a research prototype, not a validated improvement in model intelligence.

Read [the documentation](docs/README.md). The portable Agent Skill lives in `skills/mindra/` and is packaged in the private `mindra-skill` plugin for ChatGPT. It includes a concise `SKILL.md`, UI metadata, appraisal reference, standard-library Python engine, CLI and versioned configuration. No external service or model training is required.

## Local tests

```sh
cd skills/mindra/scripts
python -B -m unittest -v test_engine.py
```

Run `python run.py evaluate --input appraisal.json` from that directory; see `../references/appraisal.md` for the input schema. Use `--state prior.json` to pass the previous result's state object. The CLI does not persist files by itself.

## Packaging

The plugin package contains the skill under `skills/mindra/`, with `plugin.json` at the package root. The optional `agents/openai.yaml` supplies ChatGPT-facing metadata and invocation policy. The `.codex-plugin/plugin.json` file is retained as a compatibility manifest.

Host access to bundled scripts is runtime-dependent. A successful plugin update does not itself prove that ChatGPT can execute the bundled Python files; test that in the target ChatGPT environment. If the original script cannot be executed, report the engine as unavailable rather than emulating its output.
