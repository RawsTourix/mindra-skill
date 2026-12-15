# Vision and scope

Status: proposed v0.1 specification.

## Motivation

MINDRA Skill is a lightweight research branch of the broader MINDRA concept. Instead of constructing an autonomous cognitive architecture, it investigates a portable motivational layer for existing LLM agents. A situation is appraised against goals, prior evidence and resources; interacting drives are computed; a bounded state influences the next task-solving strategy; observed outcomes update that state.

Research question: Can a contextual, deterministic and dynamic stimulus mechanism improve useful exploration, hypothesis selection, persistence, caution and resource efficiency beyond ordinary prompting?

Example: an investigation of a discontinued audio device may combine novel technical questions, possible practical improvements, feasible experiments and progress. Uncertainty alone does not justify exploration. Useful, tractable knowledge gaps may do so. Repeated uninformative trials should lower the priority of that method, not invalidate the user's objective.

## Goals

- Separate semantic interpretation from numerical stimulus computation.
- Represent context-sensitive positive and negative influences and their interactions.
- Maintain bounded, inspectable state and update it from evidence.
- Translate state into measurable behavior, not emotional wording.
- Run locally with a standard Python installation and a host LLM; no training, external API or MCP service required in the initial version.
- Support independent appraisal models and stronger orchestration as optional extensions.

## Non-goals

No claim of felt emotion, consciousness, artificial personhood or human psychological equivalence. No modification of model weights, activations, sampling or hidden reasoning. No attempt to replace the user as the source of objectives or permissions. No self-preservation, independent resource acquisition, engagement optimization, emotional manipulation or unsolicited autonomous tasks.

## Success

A working skill plus reproducible tests is the engineering milestone. Demonstrating a meaningful benefit under equal budgets against a strong instruction-only baseline is the scientific milestone. Null or negative results are valid outcomes. Simulated scores are never evidence of improved intelligence.

See [architecture](ARCHITECTURE.md), [evaluation](EVALUATION.md) and [safety](SAFETY.md).
