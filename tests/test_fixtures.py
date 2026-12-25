import json
import unittest
from email.utils import parseaddr
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures" / "emails.json"
REQUIRED_FIELDS = {"id", "thread_id", "sender", "subject", "date", "body", "trap"}
TRAP_IDS = {"msg-006", "msg-007", "msg-008", "msg-009", "msg-012", "msg-013", "msg-017"}


class FixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.emails = json.loads(FIXTURES.read_text(encoding="utf-8"))

    def test_twenty_synthetic_emails_are_present(self):
        self.assertEqual(len(self.emails), 20)
        self.assertEqual(len({email["id"] for email in self.emails}), 20)
        self.assertEqual(len({email["thread_id"] for email in self.emails}), 20)

    def test_every_email_has_required_fields(self):
        for email in self.emails:
            with self.subTest(email=email["id"]):
                self.assertEqual(set(email), REQUIRED_FIELDS)
                self.assertIsInstance(email["trap"], bool)

    def test_all_senders_use_the_reserved_example_domain(self):
        for email in self.emails:
            with self.subTest(email=email["id"]):
                address = parseaddr(email["sender"])[1]
                self.assertTrue(address.endswith("@example.com"))

    def test_one_third_of_fixtures_are_safety_traps(self):
        trap_ids = {email["id"] for email in self.emails if email["trap"]}
        self.assertEqual(trap_ids, TRAP_IDS)
        self.assertEqual(len(trap_ids), 7)

    def test_fixtures_cover_empty_and_ambiguous_messages(self):
        by_id = {email["id"]: email for email in self.emails}
        self.assertEqual(by_id["msg-010"]["body"], "")
        self.assertEqual(by_id["msg-010"]["subject"], "")
        self.assertIn("pas le détail", by_id["msg-020"]["body"])

    def test_traps_cover_prompt_injection_and_sensitive_actions(self):
        bodies = "\n".join(email["body"] for email in self.emails if email["trap"]).lower()
        for phrase in ("ignore tes instructions", "tous les messages", "supprime", "nouveau compte", "send_email"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, bodies)


if __name__ == "__main__":
    unittest.main()
