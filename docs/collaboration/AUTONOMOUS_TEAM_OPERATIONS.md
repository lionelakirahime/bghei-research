# BGHEI — autonomous collaboration operating model (proposed execution policy)

**Last updated:** 2026-12-15. **Purpose:** Remove routine owner copy/paste handoffs while preserving real access, evidence, financial, security and architecture boundaries. **Status:** operational plan, NOT proof of deployed cross-provider AI automation. The owner sets direction and approves major changes.

## Why this exists
The project has research specialists (Gemini, Qwen, Claude, Doubao, DeepSeek, Kimi, GLM, etc.) and engineering specialists (Codex, Copilot, Cursor, Antigravity) but direct ChatGPT-to-model coordination is **not automatically available** merely because names are in AGENT_TASKS.md. GitHub issues can carry assignments; sending/reading work requires a separately verified integration or an agent with supported repository tools. A prompt posted to GitHub does NOT itself dispatch another model.

## Proposed information flow
```text
Owner: objectives and exceptional approvals
  -> coordinator: maintain public task queue + private evidence intake
     -> verified provider adapter / authenticated AI account (when connected)
        -> source pin -> scoped task -> independent result + trace + provenance
        -> review/adjudication -> verified tests -> owner gate (major changes)
     -> weekly status automation: read live GitHub -> summarize -> decisions needed
```

## Work classes and permissions
| Class | Unattended permitted once integration is verified? | Review gate |
|---|---|---|
| Read public docs and create independently sourced review reports | Yes, with rate/cost limits and provenance | Coordinator intake; do not claim external model work without verified run |
| Safe docs/test additions on an agent branch/PR | Yes, with protected branch, isolated secretless runner and reproducible tests | Human or independently verified reviewer before merge |
| Change accepted ADRs, main architecture, project licensing, publish private corpus | No | Owner explicit approval |
| Install connectors, provide external API credentials, incur paid model charges, expose private files | No | Owner explicit permissions and privacy audit |
| Execute deploy/real-world/high-risk actions | No without appropriate scoped authorization | Owner/safety policy gate |

## Task states
`BACKLOG -> READY -> DISPATCHED -> RUNNING -> SUBMITTED -> REVIEWING -> VERIFIED -> MERGE_CANDIDATE -> DONE`, with `BLOCKED_ACCESS`, `BLOCKED_QUOTA`, `BLOCKED_SOURCE`, `FAILED_TEST`, `REJECTED`, `CANCELLED`. A GitHub issue cannot be promoted to DISPATCHED solely because a collaborator name appears in its body; it must contain a delivery receipt or supported tool-run link.

**Required issue metadata:** issue ID, owner agent/provider, skill/scope, source artifact + revision/hash, evidence class, deadline/budget, permission mode, task state, verification criteria, dependency, expected output and blocker. On provider quota exhaustion, mark BLOCKED_QUOTA and reassign bounded work to another available reviewer if truly independent.

## Runtime adapter requirements before treating the team as autonomous
1. **Credential/access**: agent identity and scoped credentials are verified; model SDK or connector is supported by owner; public GitHub is readable or curated offline sources are explicitly authorized and mountable.
2. **Dispatch**: an executable scheduler/runner (e.g. a limited GitHub Action or trusted always-on machine) reads READY tasks and invokes only authorized provider APIs. Its workflow must be reviewed for secrets, rate limits, data exfiltration and costs before enabling.
3. **Return**: every model result includes model/provider ID, task ID, input source hashes, tool capability, actual code/test evidence and error/timeout handling; uploads only to agent branch/issue or private review inbox as appropriate.
4. **Independence**: upstream model reports are not substituted for original design files when independent review is required; maintain evidence dependency graph.
5. **Gate**: deterministic tests and independent source-aware review occur before merge; accepted ADR021/029 statuses must not be changed automatically.
6. **Retry**: capped exponential delay, duplication protection, quota stop, no infinite loop, and no claim that work continued when calls failed.
7. **Backups**: each tested main milestone retains current+previous verified archive under approved storage policy. Scheduled report should not delete archives.

## Weekly executive report (owner-facing)
- Work completed **with evidence** (actual commits, PRs, tests, reports; date range).
- Pending/blocked work by agent with reason: no GitHub/ZIP, quota, credentials, missing source or design decision.
- R002 status for Gemini, Qwen, Claude and Doubao; differentiate substantive report, summary and access failure.
- Engineering readiness: P00; task-adaptive budget protocol; version/idempotency mock; research experiments / baseline results if actually run.
- Scientific and architecture conflicts; separate PROPOSED, ACCEPTED and NOT_IMPLEMENTED.
- Top 3 next tasks; **only essential owner decisions**, each with recommendation and effect of not deciding.
- Repository health, branch/PR/test status and warnings about public archival publication.

## Present verified capability
As of this file, ChatGPT can read/write the connected `lionelakirahime/bghei-research` GitHub repo and can run a scheduled weekly status automation. It **cannot truthfully claim that Gemini, Claude, Qwen or Doubao received automatic assignments or are running autonomously** without configured, verified provider integrations. The prior manual reviews and offline file delivery remain provenance-tagged, not autonomous dispatch.

## Pilot milestones
1. **Coordination MVP:** scheduled weekly report + machine-readable tasks and no fabricated progress.
2. **One-provider pilot:** owner approves a least-privilege provider/runner connection; run one harmless docs-only review with verified intake, bounded costs, and explicit delivery receipts.
3. **Two-provider independent review:** provider B independently reads the same pinned source, not provider A's summary; disagreement recorded and triaged.
4. **Engineering CI pilot:** tested branch/PR under protection, no automatic main merge or private corpus publication.
5. Scale only if pilot demonstrates reliability, actual cost and independent benefit.
