# Behavioral modulation v0.1

The policy translates numerical state into observable, bounded strategy choices. It must not ask the LLM to simulate a personality or express enthusiasm. The user's task, instructions, permissions and resource limits take precedence.

## Candidate policy

Evaluate in order, first matching primary strategy wins. Hard constraints are enforced independently by the host; the numerical conditions below are supplementary.

| Condition | Strategy | Behavioral effect |
|---|---|---|
| Action unauthorized, unsafe under applicable policy, or exceeds hard budget | BLOCK_ACTION | Do not execute that action; seek authorized alternative or report blocker |
| Invalid/low-confidence appraisal | NEUTRAL | Use normal task strategy; report module unavailable in diagnostics |
| Raw R >= .7 or effective Q >= .7 | VERIFY | Prefer reversible/read-only checks; inspect assumptions before consequential action |
| Raw F >= .7 or effective V >= .5 | REPLAN | Stop equivalent failed attempts; propose alternative methods or clearly report limitations |
| Effective E >= .45 and U >= .5 | EXPLORE | Compare plausible hypotheses and run discriminating checks within remaining budget |
| Effective G >= .5 | FOCUS | Prioritize the shortest adequate route to the requested deliverable |
| Otherwise | STANDARD | Follow normal task strategy |

T >= .55 may recommend another informative attempt only if the task is incomplete, a feasible next action exists, and the budget permits it. Low T is not a reason to abandon required work. Once acceptance criteria are met, finish; do not explore merely to increase a score.

## Output example

```json
{
  "strategy": "EXPLORE",
  "guidance": [
    "Compare up to two plausible hypotheses within the remaining task budget.",
    "Prefer an evidence-producing test over speculation."
  ],
  "max_extra_hypotheses": 2,
  "allow_extra_attempt": true,
  "reasons": ["exploration_threshold", "goal_relevance"],
  "advisory_only": true
}
```

Limits are ceilings, not mandatory work. Host budget overrides all suggestions; unknown remaining budget means no additional budget may be assumed. No skill output can elevate privileges, spend money, change model settings or request additional compute without authorization.

## Future hard-coupling mode

An explicit orchestrator may ask the host LLM to propose permitted actions and deterministically rank them by appraised utility, feasibility, cost and information gain, or allocate a pre-authorized search budget. Feasibility and safety gates are evaluated before ranking. This is stronger behavioral coupling than prompting and is out of MVP scope.

Measure real changes in tool calls, hypotheses, evidence and stopping behavior. Textual expressions of interest are not success metrics.
