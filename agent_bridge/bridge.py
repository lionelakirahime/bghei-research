"""BGHEI agent connector pilot: local-only deterministic adapter and evidence validation.

NO external provider is connected by importing or executing this module.
No network, API keys, file writes, or cost-bearing actions are performed.
"""
from dataclasses import dataclass
import hashlib
import json
from typing import Callable


class BridgeError(Exception):
    def __init__(self, code: str):
        self.code = code
        super().__init__(code)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


@dataclass(frozen=True)
class Assignment:
    task_id: str
    provider: str
    source_sha256: str
    input_text: str
    operation_id: str
    max_calls: int = 1
    schema_version: str = "bghei.agent_task.v0"
    data_class: str = "PUBLIC"

    def validate(self):
        if self.schema_version != "bghei.agent_task.v0":
            raise BridgeError("VERSION_MISMATCH")
        if self.data_class != "PUBLIC":
            raise BridgeError("PRIVATE_SOURCE_NOT_AUTHORIZED")
        if not self.task_id or not self.provider or not self.operation_id:
            raise BridgeError("INVALID_TASK")
        if len(self.source_sha256) != 64 or any(c not in "0123456789abcdef" for c in self.source_sha256):
            raise BridgeError("INVALID_SOURCE_HASH")
        if not (1 <= self.max_calls <= 20) or len(self.input_text) > 100000:
            raise BridgeError("BUDGET_EXCEEDED")


class MockProvider:
    """Only fake deterministic output; never mislabel as a real AI response."""
    provider_id = "mock-v0"

    def invoke(self, task: Assignment):
        return {
            "provider_id": self.provider_id,
            "task_id": task.task_id,
            "source_sha256": task.source_sha256,
            "content": "MOCK_RESULT: " + hashlib.sha256(task.input_text.encode("utf-8")).hexdigest(),
            "test_only": True,
        }


class AgentBridge:
    """A single process owns dispatch, deduplication, and call limits.

    Provider calls must be explicitly registered; no dynamic imports.
    This prototype's in-memory journal is not crash-safe and is not production-ready.
    """
    def __init__(self, adapters=None):
        self.adapters = dict(adapters or {"mock-v0": MockProvider()})
        self.completed = {}

    def dispatch(self, task: Assignment):
        task.validate()
        identity = (task.task_id, task.operation_id)
        fingerprint = hashlib.sha256(canonical(task.__dict__).encode("utf-8")).hexdigest()
        if identity in self.completed:
            old_fingerprint, old_result = self.completed[identity]
            if old_fingerprint != fingerprint:
                raise BridgeError("IDEMPOTENCY_CONFLICT")
            return dict(old_result)
        if task.provider not in self.adapters:
            raise BridgeError("PROVIDER_UNAVAILABLE")
        # A single explicit invocation consumes one call credit.
        if task.max_calls < 1:
            raise BridgeError("BUDGET_EXCEEDED")
        result = self.adapters[task.provider].invoke(task)
        required = {"provider_id", "task_id", "source_sha256", "content", "test_only"}
        if not isinstance(result, dict) or not required.issubset(result):
            raise BridgeError("INVALID_PROVIDER_RESULT")
        if result["task_id"] != task.task_id or result["source_sha256"] != task.source_sha256:
            raise BridgeError("PROVENANCE_CONFLICT")
        if result["provider_id"] != task.provider:
            raise BridgeError("PROVIDER_ID_MISMATCH")
        if not isinstance(result["content"], str):
            raise BridgeError("INVALID_PROVIDER_RESULT")
        receipt = {
            "task_id": task.task_id,
            "operation_id": task.operation_id,
            "provider_id": result["provider_id"],
            "source_sha256": task.source_sha256,
            "output_sha256": hashlib.sha256(result["content"].encode("utf-8")).hexdigest(),
            "test_only": bool(result["test_only"]),
            "result": result["content"],
            "status": "MOCK_ONLY" if result["test_only"] else "SUBMITTED_UNVERIFIED",
        }
        self.completed[identity] = (fingerprint, dict(receipt))
        return receipt
