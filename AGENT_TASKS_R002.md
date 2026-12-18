# BGHEI R002 — architecture-skeleton review tasks

**Status:** ACTIVE ASSIGNMENTS / public sanitized review corpus. This round is **not** a complete evaluation of original v2.8/H9; historical source import remains gated. Start with AGENT_START_HERE.md and cite the revision of all documents examined.

| Agent | Task | Review question |
| --- | --- | --- |
| Claude | CLD-R002 | Are the skeleton's AAN, SNN, cognitive cycle, state owners, optional organs, proposed CCCI boundaries coherent? Where are contracts contradictory or missing? |
| Gemini | GEM-R002 | Map the public design's biological analogies to evidence, hypothesis and engineering constraint; test AAN–SNN bridging, memory/neuromodulation/routing claims against simpler baselines. |
| Qwen | QWN-R002 | Can two dummy units interoperate using the draft interface template? Audit versioning, state ownership, timeout/cancellation, idempotency and deterministic tests. |
| DeepSeek | DSK-R002 | Formalize bounded cognitive budgets and state invariants; prove or falsify simple stop/timeout strategies before proposing a ledger. |
| Kimi | KIM-R002 | Cross-check names, statuses, source coverage and traceability without treating missing private files as contradictions in the original design. |
| Doubao / 豆包 | DB-R002 | Adversarially challenge model-organ boundaries, complexity growth, alternative cognitive architectures, ablations and hidden unsupported claims. |
| GLM | GLM-R002 | Audit multi-clock state and fault tolerance, typed messages, read epochs, rollback and safe concurrent specialization. |
| Copilot | COP-R002 | Improve review navigation, broken-link detection, source coverage and documentation tests without editing architectural requirements. |
| Codex | CDX-R002 | Specify a minimal experimental vertical slice with isolated fake components, cost measurement and pass/fail tests; no general runtime build. |
| Antigravity | ANT-R002 | Build readiness/dependency matrix across the *public* skeleton, noting which remaining sources require vetting. |
| Other model | GEN-R002 | Select an overlooked, testable and explicitly bounded risk; cite exactly what you inspected. |

## Required evidence
Read: `docs/architecture/REVIEW_SKELETON_V1.md`, `docs/architecture/INTERFACE_CONTRACT_TEMPLATE.md`, `docs/research/BIOLOGICAL_CLAIMS_MATRIX.md`, `docs/architecture/PROVENANCE_AND_COVERAGE.md` and `REVIEW_REPORT_TEMPLATE.md`. State whether any original v2.8/H9 file was *actually* accessible (normally: no).

**Deliverable:** `BGHEI_<AGENT>_<TASK-ID>_<YYYY-MM-DD>.md`, optionally ZIP. Every finding must state observed location, evidence class, consequence, alternative and falsification test. If sources cannot be accessed, stop and report ACCESS_BLOCKED rather than hallucinating a review.

**Governance:** Reviews are research inputs, not automatic acceptances. CCCI is proposed. Adaptive cognitive allocation is required, while its mechanism is not selected. Do not modify main.
