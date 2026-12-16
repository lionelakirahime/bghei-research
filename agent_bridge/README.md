# BGHEI Agent Bridge — Phase 0 proof-of-contract

**Status: experimental prototype on branch; NO Gemini, Claude, Qwen, Doubao, Copilot or Antigravity connection exists through this module yet.** This prototype is deliberately independent of the AAN-SNN cognitive runtime and cannot modify its architecture, learning state or memory.

## Objective
Test one machine-readable, deterministic *task dispatch and result provenance* envelope before attempting API integration. A working mock is **not** proof that an external AI received work. The current `MockProvider` emits `MOCK_RESULT` with `test_only=true` and `MOCK_ONLY`, never `DONE`.

## Run from repository root
```sh
python -m unittest discover -s agent_bridge -p 'test_*.py' -v
```

No third-party Python dependencies are needed. This does not execute external models or access network services.

## Intentional boundaries
- The single caller owns task IDs, source hashes, cost ceiling and idempotency.
- Requests accept only explicitly public material; historical BGHEI research archives remain private until source classification and consent.
- A provider adapter must be explicitly registered and must return a correctly attributed result with source hash; unknown agents are rejected.
- Completed in-memory operations are deduplicated; altered replays are rejected. **State is NOT durable:** after a process restart a real provider call could repeat. Do not connect a billable provider until an atomic persistent journal, reservations and cancellation are implemented.
- `max_calls` is a preliminary ceiling, not a distributed resource budget. Runtime timeouts, token charges, secrets, retries, content filtering, API-specific permission checks, cost ledger and output moderation are NOT implemented.
- Do not confuse this **agent collaboration bridge** with the AAN/SNN representation bridge or propose its message schema as accepted cognitive UCR.
- An actual provider adapter requires an approved account, official SDK/API, scoped credentials, spending limit, privacy policy, independent verification and appropriate issue/PR permissions. Never store API credentials in source code or public issues.

## Follow-up before real external dispatch
1. Record owner-authorized first provider (Gemini API, Copilot cloud agent, etc.), execution venue and spend ceiling.
2. Add durable operation journal and safe retry semantics, with fake-provider fault-injection tests.
3. Implement a sandboxed one-provider adapter with *no automatic repository writes* and explicit API-call audit receipts.
4. Verify one task with pinned PUBLIC file hashes, actual provider identity and source-based output, then independently review.
5. Add a second provider and compare output under independent source exposure.
6. Accept integration only after review; **do not auto-merge this PR**.

Tracking issue: #11. Architecture contract reconciliation: #9, #10.
