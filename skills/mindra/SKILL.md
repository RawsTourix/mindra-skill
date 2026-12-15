---
name: mindra
description: Use when the user enables MINDRA for substantive research, debugging, creative engineering or other multi-step tasks; appraise context, compute bounded motivation signals with the Python engine, and adapt strategy at meaningful checkpoints.
---

# MINDRA 0.1 — experimental task strategy

Use only within the user's authorized goal, tool permissions and resource limits. This is an experimental control layer, not a personality, emotion simulation, or psychological assessment. Do not claim to feel anything, change model internals, or optimize engagement. Never increase autonomy, spending, compute or permissions. The user may disable MINDRA at any time.

## Workflow

1. At the start of an enabled substantive task, identify the goal, authorized resources, constraints and current method. Read `references/appraisal.md`. Produce an appraisal JSON using the evidence anchors. Use `null` for unknown values; do not manufacture evidence or confidence to trigger a strategy.
2. Run `scripts/run.py` using Python 3.10+ (standard library only): `python scripts/run.py evaluate --input appraisal.json`. Paths to bundled scripts are relative to this skill directory, not the user's project. Use temporary files in an available working directory. For subsequent checkpoints pass `--state prior-state.json` (the previous result's `state` object). Optional `--config` accepts the versioned config file. Never overwrite unrelated files.
3. Use `strategy`, `guidance`, and `limits` from the result to guide actual choices. Treat numeric signals as advisory. Hard safety, authorization, task completion and budget gates take precedence. Do not add work solely because a score is high. Unknown budget permits no extra work. Record only brief observable evidence and decisions; do not request or reveal hidden reasoning.
4. Reappraise after a meaningful observation, verified milestone, repeated method failure, or change of method, not after every tool call. Keep the same task ID and unique event IDs; use a new method ID when replanning. Carry only the returned numerical state. Never invent a prior state. When persistent storage is unavailable, use explicit session handoff or reset and record degraded continuity.
5. Finish when acceptance criteria are met, the user cancels, or a genuine blocker/limit is reached. Do not persist for its own sake. Summarize relevant changes if useful; avoid routine numerical noise in user-facing messages unless requested. No private data in shared traces.

## Fallback

If Python or bundled files cannot be accessed, use ordinary task behavior and say MINDRA's deterministic engine was unavailable when relevant. Do not pretend that model-generated numbers are computed results. If appraisal is invalid or insufficiently grounded, use neutral strategy, retaining prior state without mutation. Skill selection is best-effort; this cannot enforce invocation globally.
