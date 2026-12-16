# Multi-Agent Team Communication App — product specification (v0.1 proposal)

**Status:** proposal for owner's approval, not implemented. **Date:** 2026-12-15.
**Product:** reusable, project-independent human-led team coordination app, initially piloted by BGHEI. This is an operations product, **not** the AAN/SNN cognitive brain or CCCI mechanism. Keep source repositories, data and releases separate if independently productized.

## User experience
A person creates a workspace, names a project, and invites AI agents from available providers. For each agent, the user selects an approved **connection method** (official OAuth when offered, provider API key through secure secret storage, supported local agent bridge, or a verified GitHub coding agent). User chooses roles such as Research Lead, Coding Agent, Neuroscience Reviewer, Testing Reviewer, and Team Lead. A human may lead directly or designate an AI Team Lead with bounded authority.

**Critical distinction:** "Sign in to my Gemini/Claude chat account" is NOT a universal integration or license to remotely use a consumer chat session. Providers generally expose supported APIs with separately controlled authentication, quotas and billing. Never ask to paste passwords or scrape a consumer session. Display provider-specific capability, account linkage, privacy policy, actual spend, and connection-test receipt.

### Minimal screens
1. **Workspace / Team:** connected agents (real provider identity/model version), connection state, quota/cost caps, role, capabilities and permissions; add/remove/reconnect.
2. **Projects:** goals, scoped sources, repository selection, private/public classifications, accepted decisions and backlog.
3. **Team Lead dashboard:** task priority, dependencies, routing decisions, dispatch receipts, blocked quota/access, independent review queue, merge candidates, human-approval gates.
4. **Team communications:** asynchronous task threads and structured messages, evidence links, proposals, decisions, dissent, error/status receipts. Do not imitate a group chat as the sole execution source; preserve machine-readable event records.
5. **Evidence and delivery:** source commit/hash, model/provider, inputs read, reports, code branch/PR, actual test output, cost, links to immutable decision trail.
6. **Weekly report:** verified outputs, expenditure, blocked tasks, next steps, essential owner decisions.
7. **Security and billing:** scopes, connector health, secret rotation, token caps, data retention, logs, revocation and approval policies.

### Roles / permissions
- **Human owner** chooses providers, authorizes data sharing and costs, approves major architecture, publication and production changes. Can pause all activity.
- **AI Team Lead** plans/schedules, assigns within approved budget, reviews deliverables, issues bounded follow-up tasks and writes evidence to assigned branches/issues. **Cannot** approve its own major changes, self-increase funds/permissions, or bypass independent review.
- **Research AI** can read approved documents and return findings; cannot publish private content without permission.
- **Coding AI** works in isolated branch/sandbox, requires CI and review before main merge.
- **Independent reviewer** accesses source directly; report from team lead is not a substitute.

### Proposed minimal event contracts
`AgentConnection {agent_id,provider,auth_method,connection_status,capabilities,model_id,permission_scopes,cost_policy}`
`Task {task_id,project_id,owner_agent_id,source_commit,source_hashes,data_classification,acceptance_tests,budget,status,deadline}`
`DispatchReceipt {attempt_id,task_id,actual_provider_id,model_id,submitted_at,source_hashes,status,remote_run_id,tool_receipts}`
`WorkResult {task_id,provider_id,model_id,input_manifest,artifact_refs,tests,token_cost,uncertainty,actual_run_status}`
`Decision {decision_id,owner_id,proposal_refs,status,required_approval,independent_review_refs,rollback_ref}`
`ConversationEvent {thread_id,task_id,sender,recipient,event_type,payload_ref,causal_parent,timestamp,visibility}`

Use durable transactional task/state storage with idempotency; never trust model-generated provider IDs without the adapter's authenticated receipt. The model only proposes; executor enforces policies.

### Architecture
- **UI:** local-first desktop/web app with team, projects, tasks, evidence and approval console.
- **Backend / coordination service:** persistent event ledger, task queue, scheduler, Team Lead policy engine, review/approval gate, worker status and weekly reports.
- **Provider adapters:** Gemini, Claude, OpenAI/Codex and other supported APIs; each maps common contracts to provider-specific abilities, returns verified receipts, and exposes rate/credit limits.
- **Development adapters:** GitHub first; optional VS Code extension/local sidecar, Copilot coding agent where supported, Antigravity local/official adapter only after verified integration.
- **MCP:** optional interoperable tool layer for authorized resource access; MCP OAuth is for supported tool servers, not a generic login for consumer AI-chat accounts.
- **Security:** server-side encrypted secrets, minimal scopes, outbound-data guard, consent per sensitive source, human pause, capped retries and budgets, provider policy compliance, optional per-project isolation.
- **Offline fallback:** file-based JSON task bundle/import with hash verification where provider API/connector is missing. Label MANUAL, not AUTONOMOUS.

## MVP acceptance test
1. Owner creates workspace and project, chooses team lead, and connects **two real model API providers** via supported mechanisms. No passwords or provider secrets exposed in GitHub.
2. Team lead delegates a public-doc research question with pinned hash to provider A; receives authenticated result; verifies against source.
3. Provider B independently reads the same pinned source, reviews with explicit findings, and returns its own authenticated receipt.
4. A fault injection for quota exhaustion, malformed output, duplicate task and timeout produces bounded failure and requeue/escalation, never fabricated completion.
5. A coding assignment creates a reviewable branch/PR; tests are recorded and merge requires independent review.
6. Owner sees human-readable summary, cost, provenance, permissions and blockers and can revoke access/stop tasks.
7. Weekly report is generated from durable events, not merely AI-written narratives.

**Success criterion:** end-to-end human instruction -> verified autonomous provider dispatch -> evidence-backed result -> independent review -> owner report, without manual copy/paste. If one provider is unavailable, the system identifies the blocker and can propose reassignment.

## Two-week pilot scope (Dec 15–29, 2026)
- **Week 1:** stable mock contract, local SQLite journal, basic task queue and Team Lead runbook, deterministic tests; connect one approved provider only after token/budget policy.
- **Week 2:** independently connected second provider, basic web UI, review gating, GitHub branch/PR workflow, pause/revocation and weekly-report demonstration.
- **Out of scope for the pilot:** seamless login for every consumer chat app, claims of controlling existing personal chat histories, fully unsupervised main merges, sending private BGHEI historical corpus to providers without authorization, general autonomous software installation, vendor-independent identical feature sets.

## Decisions requiring owner approval
- Choose **standalone app** (recommended, reusable for any human-led project) vs BGHEI-specific interface.
- Choose first two provider integrations and execution venue (local PC, private server, managed cloud); document account eligibility and costs.
- Approve a small API spend cap and data-sharing policy before live calls.
