# Biological evidence vs cognitive hypotheses vs engineering invariants

**Status:** RESEARCH INTAKE MATRIX / unverified claims not accepted as neuroscience. This is an audit framework, not a peer-reviewed literature review. Every listed biological mechanism needs source-specific citations and boundary conditions before promotion.

| BGHEI theme | Biological analogy / question | Claim class | Evidence and next falsification |
| --- | --- | --- | --- |
| Spike-based computation | Neural spikes, local synaptic and membrane timescales | BIO-ANALOGY | Specify neuron model/spike encoding and compare against matched rate-based baseline on accuracy, latency, compute |
| Semantic association / AAN | Distributed associative memory and pattern completion | COG-HYPOTHESIS | State exact mechanism; test partial-cue retrieval and false recognition on held-out concepts |
| Episodic vs consolidated learning | Hippocampal/cortical timescale differences | BIO-INSPIRED DESIGN | Compare fast episode buffer + replay with direct updates for retention and interference |
| Neuromodulation | Valence, salience, learning-rate or global gain modulation | BIO-ANALOGY | Declare modeled variables and causal intervention tests; no direct mapping to neurotransmitter without evidence |
| Specialized clusters | Functional specialization and routing/gating | COG-HYPOTHESIS | Compare fixed topology, sparse gating and structural adaptation on equal budget |
| CCCI nested collective coordination | No specific biological equivalence asserted | PROPOSED COGNITIVE MECHANISM | Ablate against simpler scheduler/no-CCCI baselines; require value per compute |
| Evidence and prospective verification | Scientific discipline rather than neural fidelity | ENG-INVARIANT | Separate formation from held-out tests; preserve rejected evidence |
| Snapshot / event log / version contract | Software reliability, not a brain process | ENG-INVARIANT | Failure injection, replay, compatibility and correction audit |
| Adaptive cognitive budgeting | Resource-limited effort allocation | REQUIRED CAPABILITY, ALGORITHM OPEN | Compare cost-adjusted task accuracy, deadline success and graceful stopping against fixed-depth baseline |

## Review questions
1. Which precise biological result, species, paradigm and source supports the analogy? What does it *not* support?
2. What is a falsifiable prediction distinct from an engineering objective?
3. Is the mechanism an observed biological fact, a computational hypothesis, or a software invariant?
4. Does an alternative algorithm achieve the same goal more simply?
5. Does a positive result survive isolated data, independent seeds, model ablation and holdout tasks?

Reviewers must not upgrade a biological analogy into established neuroscience without original evidence.
