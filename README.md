# MINDRA Skill

Experimental psychology-inspired task strategy for LLM agents. Version 0.1.0 is a research prototype, not a validated improvement in model intelligence.

Read [the documentation](docs/README.md). The portable skill lives in `skills/mindra/`, with a standard-library Python engine, explicit task-scoped state handoff and advisory strategy policy. No network service is required.

## Local tests

```sh
cd skills/mindra/scripts
python -B -m unittest -v test_engine.py
```

Run `python run.py evaluate --input appraisal.json` from that directory; see `../references/appraisal.md` for a sample. Use `--state prior.json` to pass the previous result's state object. The CLI does not persist files by itself. Host integration, cross-language appraisal calibration, and behavioral efficacy remain to be tested.
