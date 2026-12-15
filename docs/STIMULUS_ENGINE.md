# Deterministic stimulus and state engine v0.1

This is a candidate engineering model, not an equation set taken from CPM, Psi or any psychological publication. All constants are provisional and versioned. Inputs follow [APPRAISAL.md](APPRAISAL.md).

## Instantaneous drives

For accepted inputs in [0,1]:

- Exploration E = N * K * A * U
- Achievement G = U * A
- Persistence T = U * A * (1 - F) * (1 - C)
- Caution Q = R
- Method avoidance V = max(R * (1 - A), F * (1 - A), C * (1 - U))

The first expression operationalizes the joint contribution of novelty, information gap, tractability and goal value. It is an instrumental exploration score, not a psychological measure of curiosity. High agency never cancels caution. Avoidance is a method-level reappraisal signal, never a reason to ignore a user goal. Cost reduces persistence but not permission to complete required work.

Progress feedback: when P is known and sufficiently confident, set effective instantaneous persistence T = T * (0.5 + 0.5 * P). When P is unknown, leave T unchanged. This multiplier is a simple proxy, not a learning-progress algorithm. Future variants may estimate change in validated prediction error or information gain. Evaluate whether this multiplier prematurely discourages valuable long-horizon tasks.

## State

Let S be the five raw drives (E,G,T,Q,V); M be their smoothed state. Initialize M = S on the first valid event. On each distinct later event, M_next = (1-alpha) * M_previous + alpha * S. Default alpha = 0.35. Require finite alpha in [0,1]. No elapsed-time decay is assumed. The engine is event-driven.

For policy, effective caution = max(Q, M_next.Q); other effective drives = M_next. Policy may use instantaneous risk/failure for immediate replan or stop checks. Never smooth away hard constraints.

State fields: schema_version, config_version, task_id, method_id (if provided by host), last_checkpoint_id, processed_event_ids, step, drives, optional last_observed_progress. Initial step is 1. Task changes reset state; method changes reset failure history and method-scoped avoidance/persistence to current raw values, while other task drives may retain continuity. For MVP keep one active state per task; no global personality state.

Replays return the original result or an explicit duplicate status without updating state. Use event IDs scoped to task; reject conflicting payload reuse. Configuration changes require explicit reset or migration, never silent reinterpretation. Validate prior state as strictly as appraisal input.

## Worked example

N=.9, U=.95, K=.85, A=.85, P unknown, R=.15, C=.2, F=.1:

- E = .6177375
- G = .8075
- T = .5814
- Q = .15
- V = .0225

A later event with a high failure value and low agency reduces exploration and persistence and raises method avoidance. It does not cancel the original objective.

## Invariants

Every drive remains bounded. E is zero if any required multiplicative factor is zero. Holding other variables constant, raising R cannot lower Q; raising F or C cannot raise T; zero U makes E/G/T zero. Smoothing is a convex combination and cannot exceed its inputs. Same input/state/config yields same output (no randomness, timestamps or network in the core). Invalid events produce no state mutation.

All formula variants, thresholds and rounding choices must be recorded with a config version. Store full precision; round only for display. See [modulation](MODULATION.md).
