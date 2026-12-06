import unittest

from scripts.core import load_fixture, redact_pii, run


class HarnessTests(unittest.TestCase):
    def test_redacts_email_and_identifier(self):
        safe = redact_pii({"email": "person@example.com", "id": "1234-5678-9012"})
        self.assertEqual(safe["email"], "[REDACTED_EMAIL]")
        self.assertEqual(safe["id"], "[REDACTED_IDENTIFIER]")

    def test_demo_finds_numeric_mismatch(self):
        result = run()
        self.assertEqual(len(result.mismatches), 1)
        self.assertEqual(result.mismatches[0]["field"], "balance")
        self.assertEqual(result.metrics["requirement_recall"], 1.0)

    def test_fixture_is_loadable(self):
        self.assertEqual(load_fixture()["source_id"], "SPEC-EXAMPLE-001")


if __name__ == "__main__":
    unittest.main()
