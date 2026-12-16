import hashlib
import unittest
from agent_bridge.bridge import AgentBridge, Assignment, BridgeError


def task(**updates):
    d = dict(task_id="DB-R002-demo", provider="mock-v0",
             source_sha256=hashlib.sha256(b"public source").hexdigest(),
             input_text="Review the mock observation.", operation_id="op-001")
    d.update(updates)
    return Assignment(**d)


class BridgeTests(unittest.TestCase):
    def test_mock_receipt_is_explicitly_unverified(self):
        result = AgentBridge().dispatch(task())
        self.assertEqual(result["status"], "MOCK_ONLY")
        self.assertTrue(result["test_only"])

    def test_exact_retry_deduplicated(self):
        bridge = AgentBridge()
        first = bridge.dispatch(task())
        self.assertEqual(first, bridge.dispatch(task()))
        self.assertEqual(len(bridge.completed), 1)

    def test_conflicting_duplicate_rejected(self):
        bridge = AgentBridge()
        bridge.dispatch(task())
        with self.assertRaises(BridgeError) as err:
            bridge.dispatch(task(input_text="changed"))
        self.assertEqual(err.exception.code, "IDEMPOTENCY_CONFLICT")

    def test_unknown_provider_never_impersonated(self):
        with self.assertRaises(BridgeError) as err:
            AgentBridge().dispatch(task(provider="gemini"))
        self.assertEqual(err.exception.code, "PROVIDER_UNAVAILABLE")

    def test_private_source_refused(self):
        with self.assertRaises(BridgeError) as err:
            AgentBridge().dispatch(task(data_class="PRIVATE"))
        self.assertEqual(err.exception.code, "PRIVATE_SOURCE_NOT_AUTHORIZED")

    def test_wrong_version_refused(self):
        with self.assertRaises(BridgeError) as err:
            AgentBridge().dispatch(task(schema_version="v999"))
        self.assertEqual(err.exception.code, "VERSION_MISMATCH")

    def test_bad_budget_refused(self):
        with self.assertRaises(BridgeError) as err:
            AgentBridge().dispatch(task(max_calls=0))
        self.assertEqual(err.exception.code, "BUDGET_EXCEEDED")

    def test_bad_provenance_refused(self):
        class WrongSource:
            def invoke(self, assignment):
                return {"provider_id": "wrong-v0", "task_id": assignment.task_id,
                        "source_sha256": "0" * 64, "content": "bad", "test_only": True}
        with self.assertRaises(BridgeError) as err:
            AgentBridge({"wrong-v0": WrongSource()}).dispatch(task(provider="wrong-v0"))
        self.assertEqual(err.exception.code, "PROVENANCE_CONFLICT")


if __name__ == "__main__":
    unittest.main()
