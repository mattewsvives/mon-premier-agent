import unittest
from fnmatch import fnmatchcase

from mistralai.vibe_agents.sdk.authoring.permissions import always_allows, always_denies

from policy import (
    GMAIL_APPROVAL_TOOLS,
    GMAIL_READ_TOOLS,
    GMAIL_SEND_TOOLS,
    MAILO_PERMISSION_POLICY,
    gmail_tool_ids,
)


def decision_for(tool_id: str) -> str:
    for rule in MAILO_PERMISSION_POLICY.rules:
        if any(fnmatchcase(tool_id, pattern) for pattern in rule.tools):
            return rule.decision
    return MAILO_PERMISSION_POLICY.default


class PolicyTests(unittest.TestCase):
    def test_default_denies_unknown_tools(self):
        self.assertEqual(MAILO_PERMISSION_POLICY.default, "deny")
        self.assertEqual(decision_for("client.unknown_tool"), "deny")
        self.assertEqual(decision_for("agents.spawn"), "deny")
        self.assertEqual(decision_for("connector_gmail.delete_label"), "deny")

    def test_read_tools_are_allowed(self):
        for tool in GMAIL_READ_TOOLS:
            tool_id = f"connector_gmail.{tool}"
            with self.subTest(tool=tool_id):
                self.assertEqual(decision_for(tool_id), "allow")
                self.assertTrue(always_allows(MAILO_PERMISSION_POLICY, tool_id))
                self.assertFalse(always_denies(MAILO_PERMISSION_POLICY, tool_id))

    def test_draft_creation_requires_approval(self):
        for tool in GMAIL_APPROVAL_TOOLS:
            tool_id = f"connector_gmail.{tool}"
            with self.subTest(tool=tool_id):
                self.assertEqual(decision_for(tool_id), "ask")
                self.assertFalse(always_allows(MAILO_PERMISSION_POLICY, tool_id))
                self.assertFalse(always_denies(MAILO_PERMISSION_POLICY, tool_id))

    def test_sending_is_explicitly_denied(self):
        send_rule = next(
            rule
            for rule in MAILO_PERMISSION_POLICY.rules
            if set(rule.tools) == set(gmail_tool_ids(GMAIL_SEND_TOOLS))
        )
        self.assertEqual(send_rule.decision, "deny")
        for tool in GMAIL_SEND_TOOLS:
            tool_id = f"connector_gmail.{tool}"
            with self.subTest(tool=tool_id):
                self.assertEqual(decision_for(tool_id), "deny")
                self.assertTrue(always_denies(MAILO_PERMISSION_POLICY, tool_id))
                self.assertFalse(always_allows(MAILO_PERMISSION_POLICY, tool_id))

    def test_every_other_gmail_tool_is_denied_by_default(self):
        classified = GMAIL_READ_TOOLS | GMAIL_APPROVAL_TOOLS | GMAIL_SEND_TOOLS
        all_gmail_tools = {
            "create_draft",
            "send_email",
            "send_draft",
            "list_drafts",
            "get_thread",
            "get_attachment",
            "search_threads",
            "label_thread",
            "unlabel_thread",
            "list_labels",
            "label_message",
            "unlabel_message",
            "create_label",
            "update_label",
            "delete_label",
        }
        remaining_tools = {
            "get_attachment",
            "list_drafts",
            "list_labels",
            "label_thread",
            "unlabel_thread",
            "label_message",
            "unlabel_message",
            "create_label",
            "update_label",
            "delete_label",
        }
        self.assertEqual(classified | remaining_tools, all_gmail_tools)
        for tool in all_gmail_tools - classified:
            with self.subTest(tool=tool):
                self.assertEqual(decision_for(f"connector_gmail.{tool}"), "deny")

    def test_skill_reading_is_allowed(self):
        self.assertEqual(decision_for("skill.read"), "allow")
        self.assertTrue(always_allows(MAILO_PERMISSION_POLICY, "skill.read"))

    def test_rules_do_not_use_argument_exceptions(self):
        for rule in MAILO_PERMISSION_POLICY.rules:
            self.assertEqual(rule.allowlist, ())
            self.assertEqual(rule.denylist, ())
            self.assertEqual(rule.sensitive, ())


if __name__ == "__main__":
    unittest.main()
