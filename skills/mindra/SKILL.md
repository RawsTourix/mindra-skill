---
name: mindra
description: Use when MINDRA is enabled for a substantive task, or when the user asks for contextual appraisal and evidence-driven strategy adaptation during research, debugging, engineering, planning, or other multi-step work. Compute bounded stimulus signals with the bundled deterministic Python engine and update task-scoped state at meaningful checkpoints.
---

# MINDRA 0.1 — experimental task strategy

MINDRA is an advisory appraisal and strategy layer. It is not a personality, an emotion simulator, a psychological assessment, or a change to model internals. Do not claim subjective feelings or consciousness. User instructions, safety requirements, tool permissions, and resource limits always take precedence. The user may disable MINDRA at any time.

## Workflow

1. **Scope the task.** Identify the user's goal, acceptance criteria, authorized resources, constraints, remaining budget if known, and current method. Create a stable task ID. Do not create additional goals.
2. **Appraise the situation.** Read `references/appraisal.md`. Estimate the eight specified criteria from task-relevant evidence. Distinguish observed facts, user goals, and estimates. Use `null` with confidence `0` for unknown values. Every known value must reference evidence. Confidence is not a statistical probability; do not inflate it to pass validation.
3. **Resolve the bundled engine.** Use the actual skill-resource location supplied by the host to locate `scripts/run.py`, `scripts/stimulus_engine.py`, and `assets/default-config.json`. Do not assume the current working directory is the skill directory, guess an installation path, or substitute repository files. Invoke the original `run.py` using its resolved path with Python 3.10+ and the standard library. The CLI resolves its default configuration relative to its own file.
4. **Execute and verify.** Supply the appraisal JSON through a temporary file or stdin (`--input -`). For subsequent checkpoints, write the exact previous result's `state` object to a temporary JSON file and pass it with `--state`. Capture the command, exit code, stdout, and stderr. Accept a computed result only when the original process actually ran, exited successfully, and returned valid JSON. Do not reproduce formulas mentally or claim model-generated numbers are engine output.
5. **Apply the result.** Use the returned `strategy`, `guidance`, and `limits` to inform actual choices. Signals are advisory, not authorization. Never exceed the existing budget, perform an unsafe or unauthorized action, or continue after completion merely because a score is high. Unknown remaining budget permits no additional work.
6. **Update at meaningful checkpoints.** Reappraise after a material observation, verified milestone, repeated low-yield failure, method change, or significant risk change—not after every tool call. Keep the task ID; use a unique event ID for each distinct event and the appropriate event type. Change `method_id` when the method changes. Pass the exact returned state forward. Do not invent or silently reset prior state.
7. **Finish.** Stop when acceptance criteria are met, the user cancels, or a genuine blocker or limit is reached. Submit `task_end` only with a valid appraisal. If the engine returns `NEUTRAL`, preserve the previous state exactly as returned; do not claim the task was closed unless the engine confirms it.

## Runtime fallback

If the host does not expose the bundled scripts as executable files, Python is unavailable, or the original process cannot be run, report `ENGINE_UNAVAILABLE` and continue the user's task using ordinary authorized behavior. Do not copy code out of documentation, reconstruct missing files, download a replacement, or simulate a successful execution. If appraisal validation fails or required evidence is insufficient, report the engine's `NEUTRAL` result and do not mutate state.

## State and diagnostics

State is scoped to one task. The engine is deterministic and does not persist state itself; the caller owns state handoff. If temporary storage or continuity is unavailable, explicitly report degraded continuity or start a new task only when appropriate. Keep a compact audit record of task/event IDs, appraisal values and evidence references, engine execution status, returned signals, strategy, chosen action, and any reason for overriding the recommendation. Do not request or disclose hidden reasoning, credentials, private project data, or unnecessary personal information. Routine user-facing replies need not include numerical diagnostics unless requested.
