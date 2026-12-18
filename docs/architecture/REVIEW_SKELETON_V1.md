# BGHEI architecture: sanitized review skeleton v1

**Status:** PUBLIC REVIEW DERIVATIVE / 2026-12-15. This is a newly curated summary of the historical AAN-SNN v2.8/H9 design and BGHEI direction, **not** the canonical master plan, a substitute for full archived specifications, or evidence of an implemented AGI. All interface signatures below are design targets unless specifically described as historical reference behavior. This document is safe to discuss in public review; follow source restrictions in PUBLICATION_STATUS.md.

## Identity and architecture status
- **BGHEI:** umbrella research program for biologically grounded hybrid evolving intelligence.
- **AAN-SNN v2.8/H9:** historical architectural baseline. AAN (Attribute Associative Network) and SNN (Spiking Neural Network) are foundational mechanism families, not the entire system. H9 denotes a historical handoff/research revision label, not an independent confirmed software release.
- **CCCI:** proposed Collective Coordinated Cascaded Intelligence internal cognitive microarchitecture (research proposal in ADR029), not an accepted or validated mechanism.
- **Accepted requirement:** task-adaptive cognitive reasoning/resource allocation. The controller algorithm and ownership split are not yet selected.
- **Runtime status:** reference bootstrap described in archived v0.1.2 materials; complete learning system, integrated architecture, CCCI, multimodal product, and dynamic structural evolution are **NOT IMPLEMENTED**. Historical test counts do not validate the full system.

## Layers and communication
1. **Input/access layer:** authorized text/audio/vision sources, evidence and origin tracking; external material is untrusted.
2. **Perception/encoding layer:** modality-specific preprocessing and versioned features; SNN may encode event/spike dynamics; optional LLM/vision/speech organs return typed candidate results.
3. **Cognitive and associative layer:** canonical semantic AAN identities, context and evidence, episodic/semantic memory, candidate hypotheses, reasoning and evaluation. Keep identity distinct from spiking neurons and overlapping neural assemblies.
4. **Specialist units/clusters:** specialized cognitive, neural and computational participants; registered stable IDs, scoped task state, typed routing, local computation, bounded execution.
5. **Coordination/decision layer:** activity scheduling, cost/priority gating, action arbitration, uncertainty and stop/escalate policy. CCCI is a possible nested specialist-coordination mechanism, not a prerequisite for the required capability.
6. **Output/feedback layer:** authorized action/output; subsequent observed outcomes; evidence admission, learning and correction through versioned state changes.
7. **Control, maintenance and safety planes:** budgets, inhibition/homeostasis, provenance, authorized write paths, version migration, evaluation, recovery and candidate evolution.

## Distinct entities
`ConceptIdentity` (canonical sense), `AANUnit` (runtime associative cognitive unit), `NeuronInstance` (dynamical spiking element), `NeuralAssembly` (versioned distributed activation), `FunctionalCluster` (task-scoped participant grouping), `SourceRecord` (document/sensory provenance), `KnowledgeAssertion` (scope/evidence/version) and `TaskContext` are not synonyms. These distinctions prevent a concept being mistaken for one physical or simulated neuron.

## Closed-loop cognition: target, not implemented
`assess task → select strategy/units/budget → execute → monitor evidence and costs → adjust or retrieve information → stop/abstain/escalate → learn from authorized outcome`. All loops require limits, explicit terminal states, causal time and idempotent event IDs. The historical cognitive knowledge-verification design uses: candidate generation, evidence-plan, real observation, source assessment, comparison, provisional conclusion, prospective independent check and integration/rejection. Valid endings include INTEGRATED, REJECTED, INSUFFICIENT and BUDGET_EXHAUSTED; generated answers are not self-verifying evidence.

## State ownership: extracted target boundaries
| State class | Intended authority | Known status / boundary |
| --- | --- | --- |
| Environment/body truth | Environment step | Sensor data excludes hidden oracle truth |
| Lifetime/episode clocks | Coordinator | Lifetime monotonic across episodes |
| LIF/spiking tick and internal bridge state | Observation bridge | Same observation_id is idempotent; policy recomputation does not advance tick |
| Policy parameters | Model optimizer / single learner | Separate from frozen reference reservoir |
| Knowledge assertions / provenance / correction history | Authorized single-writer knowledge store | Append provenance and versions, do not rewrite evidence silently |
| Unit-local state and proposals | Unit dispatch + authorized writer | Versioned proposals, scoped permissions |
| Candidate structural topology | Evolution controller in isolated trial branch | Benchmark before promotion; runtime evolution not demonstrated |
| Task / cognitive budget | **TO BE SPECIFIED** | Required constraint; controller/ledger placement remains a candidate, not accepted |

This is an orientation map, not a claim that all described modules exist in source code.

## Mandatory research gates
- Test AAN↔SNN and model-organ bridge in both directions, including uncertainty/rejection and reproducible causal interventions.
- Compare every extra mechanism against simple non-spiking/non-cascaded baselines with matched samples, compute, and held-out evaluations.
- Preserve individual learning and experience provenance; quarantined shared knowledge is not automatically accepted.
- Separate fast functional routing from proposals for slower topology change; check representational compatibility after change.
- Separate reversible internal state restoration from external compensating actions and irreversible outputs.
- Track epistemic categories: biological evidence, proposed cognitive mechanisms, and software safety invariants.

## Provenance / what to ask next
This summary is derived from project design/archive sections historically labelled `CURRENT_DESIGN.md`, `docs/architecture/cognitive-cycle.md`, `docs/architecture/functional-cell-regions.md`, `docs/architecture/biological-core-foundation-organs.md`, `docs/architecture/individual-collective-learning.md`, `docs/architecture/ccci-integrated-microarchitecture.md`, `docs/architecture/BGHEI_DIRECTION_2026-12-15.md`, and accepted ADRs. The original complete source is preserved in the private project archive; the public subset must not be mistaken for exhaustive normative coverage. Historical source document paths here are **provenance identifiers**, not links to existing repository files. See [PROVENANCE_AND_COVERAGE.md](PROVENANCE_AND_COVERAGE.md).
