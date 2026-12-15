# Scientific foundations

Status: conceptual synthesis, not a validated psychological model.

## Source-to-design mapping

| Source | Established or proposed concept in the source | MINDRA adaptation | Limitation |
|---|---|---|---|
| Scherer, Component Process Model (CPM) [R1, R2] | Context-sensitive appraisal of events and dynamic response coordination | Structured appraisal of novelty, relevance, consequences, coping potential and constraints | CPM does not provide our exact variables, coefficients or drive equations |
| Silvia, appraisal structure of interest [R3] | Novelty/complexity and perceived ability to understand contribute to interest; four human experiments support this account | Couple novelty with tractability rather than reward novelty alone | Human findings do not establish effects on LLMs |
| Eccles & Wigfield [R4] | Motivation relates to expected success and task value; costs also matter in expectancy-value approaches | Separate utility, action feasibility and resource cost | Not a direct implementation of the full theory |
| Dörner's Psi / Bach's MicroPsi [R5] | Motivation and cognition are integrated within a cognitive architecture | Separate drives, persistent state and bounded behavioral modulation | No full Psi implementation, need model or cognitive simulation |
| Oudeyer & Kaplan [R6] | Computational intrinsic motivation and distinctions between novelty, prediction and learning progress | Reward useful reduction of uncertainty; penalize repeated information-free trials | Project evidence scores are proxies, not an actual learning-progress estimator unless validated |
| Erdemli, Audrin & Sander, IAMEC [R7] | Theoretical integration of epistemic curiosity, appraisal and reward accounts; coping can distinguish curiosity and avoidance | Consider relevance, novelty, uncertainty and coping jointly; defer richer dynamics | Theoretical propositions need further tests; instrumental task exploration is not identical to epistemic curiosity |
| W3C EmotionML [R8, R9] | Machine-readable descriptions of emotion-related appraisals and vocabularies | Inspiration for naming and schema interoperability | Vocabulary note is non-normative; MINDRA JSON is not EmotionML-conformant |

## Design interpretation

CPM is the primary appraisal framework. Silvia and expectancy-value theory provide a minimal basis for interaction terms. Psi motivates state and behavior separation; learning-progress work motivates feedback. IAMEC is an extension candidate, not an additional competing subsystem in v0.1.

Use functional terminology: interest-like exploration drive, achievement drive, persistence drive, caution and method avoidance. These are control signals, not measured emotional states. The project-specific equations are falsifiable engineering hypotheses and must not be attributed to the cited authors.

Human motivation is richer than task performance and includes biological, social and cultural processes excluded from this prototype. The project does not establish that its proxy variables correspond to human psychometrics. The scientific question concerns observable agent behavior.

## Evidence policy

Distinguish empirical findings in humans, computational theories, conceptual analogies and our own results. Cite primary publications for theoretical claims. Keep literature, code, configuration and benchmark versions traceable. Never report a numerical parameter as empirically established unless supported by a documented calibration study.

See [references](REFERENCES.md).
