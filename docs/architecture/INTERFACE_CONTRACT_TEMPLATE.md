# Draft component interface contract — for review, not accepted implementation

**Status:** PROPOSED TEMPLATE / NOT IMPLEMENTED. Compare against existing v2.8/H9 contracts before accepting.

Each component or unit specification should record:

| Field | Meaning |
| --- | --- |
| component_id, semantic role | Identity, responsibility, allowable operations |
| contract_version, compatibility_range | Semantic/message schema versions and migration |
| task_id, branch_id, read_epoch | Isolated context; forbid cross-evaluation leakage |
| input_ports and schemas | Data types, expected origin, confidence, source references |
| output_ports and schemas | Results, uncertainty, errors, proposed learning changes |
| state_classes | Owner, authorized writers/readers, consistency and persistence |
| timing | Clock domain, expected latency, expiration/TTL, ordering/idempotency |
| resource_limits | Time, compute, memory, calls, escalation and stopping |
| action_permissions | External effects, approval and risk class |
| correction, rollback and failure | Snapshots, append-only corrections, compensation and safe terminal output |
| observability | Event IDs, causal lineage, metrics, trace and typed error codes |
| structural lifecycle | Register, test, shadow, promote, downgrade, deactivate |

## Example envelope, illustrative only
```json
{
  "schema_version": "draft-1",
  "operation_id": "op-example",
  "task_id": "task-example",
  "branch_id": "review-sandbox",
  "source_component": "perception-demo",
  "destination_component": "associative-demo",
  "payload_ref": "evidence-id",
  "causal_time": 0,
  "ttl": 4,
  "budget": {"max_steps": 20, "deadline_ms": 2000},
  "read_epoch": "revision-example",
  "status": "REQUEST"
}
```

**Important:** `deadline_ms` and `max_steps` are *illustrative local units*; no system-wide budget-token protocol is accepted yet. The actual historical design uses versioned organ requests, observation bridge IDs and single-writer semantics; do not replace its contracts without review.

## Completeness test
A reviewer should be able to model two components and specify who may write state, which versioned messages they exchange, how duplicate messages behave, how budget exhaustion stops execution, and what tests would falsify compatibility. If not, the interface is underspecified.
