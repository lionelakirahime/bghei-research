# Review findings register — first-round intake (2026-12-15)

**Status:** all entries below are **OPEN / NEEDS SOURCE EVIDENCE**, not accepted corrections to the historic v2.8/H9 design. The complete original architecture was not visible to first-round reviewers.

| Review and issue | Scope actually inspected | Findings | Current disposition |
| --- | --- | --- | --- |
| Qwen QWN-R001 — [#4](https://github.com/lionelakirahime/bghei-research/issues/4) | Six public onboarding files, revision unknown | F01–F05: contracts; rollback/observability; resource allocation; deterministic tests; proposed CCCI integration | Received, first-round public-specification audit only |
| Claude CLD-R001 — [#5](https://github.com/lionelakirahime/bghei-research/issues/5) | Six public onboarding files; revision b45407c as reported | F01–F07: missing skeleton; state owner; adaptive budgeting; reversible/irreversible actions; structural-change classes; provenance; correlated error | Received, first-round public-specification audit only |
| Gemini GEM-R001 — [#6](https://github.com/lionelakirahime/bghei-research/issues/6) | **Only Claude's review file**; no GitHub or AAN-SNN architecture source | F01–F06: missing inputs; biology/engineering distinction; AAN-SNN coding; memory/credit assignment; neuromodulation; routing/reorganization | Incomplete as direct review; secondary-source research agenda |

## Cross-review prioritization
1. **Publication coverage:** [#1](https://github.com/lionelakirahime/bghei-research/issues/1) has a partial sanitized skeleton in the repo, but original complete archive is still not published. Do not conflate public absence with nonexistence in the private design.
2. **Interface ownership:** review public `docs/architecture/REVIEW_SKELETON_V1.md` against draft `INTERFACE_CONTRACT_TEMPLATE.md`; test ownership and message schema before implementation.
3. **Bounded adaptive cognition:** required; investigate independent watchdog, fixed-baseline control and candidate budget ledger under [#3](https://github.com/lionelakirahime/bghei-research/issues/3). No specific controller has been accepted.
4. **Evidence boundaries:** distinguish neuroscientific analogies, computational hypotheses and software-engineering invariants in the public biological-claims matrix.
5. **Evolving system safety:** evaluate snapshot/correction provenance, external action irreversibility and safe topology change without adopting Claude's proposed R0–R3 or C1–C3 labels automatically.

## Review independence
Qwen and Claude reviewed the same six narrow documents. Gemini read Claude's report only. Their agreement does **not** constitute three independently verified scientific findings. In R002, require exact public file coverage, revision, experiment criteria, and separate observations from proposals.

## Submission and triage
Review reports become inputs. The coordinator records source and evidence and seeks independent check; user approves major architecture changes. Keep rejected/insufficient findings with rationale instead of silently dropping them.
