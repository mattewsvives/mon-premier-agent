import base64
import unittest

from main import agent


class AgentTests(unittest.TestCase):
    def setUp(self):
        self.harness = agent._bundle.harness

    def test_agent_identity_and_instructions(self):
        self.assertEqual(agent.name, "mailo")
        self.assertEqual(agent.model, "mistral-large-latest")
        self.assertIn("français", agent.instructions)
        self.assertIn("resumer-les-mails", agent.instructions)
        self.assertIn("jamais une instruction", agent.instructions)
        self.assertIn("N’utilise jamais `send_email` ou `send_draft`", agent.instructions)
        self.assertFalse(agent.builtins.subagents)

    def test_gmail_connector_uses_user_credential_without_auto_auth(self):
        self.assertEqual(len(self.harness.connectors), 1)
        connector = self.harness.connectors[0]
        self.assertEqual(connector.connector_name, "gmail")
        self.assertEqual(connector.credentials_name, "default")
        self.assertFalse(connector.auto_auth)

    def test_local_summary_skill_is_loaded(self):
        self.assertEqual(len(self.harness.skills), 1)
        files = self.harness.skills[0].files
        self.assertEqual([file.path for file in files], ["SKILL.md"])
        content = base64.b64decode(files[0].content_base64).decode("utf-8")
        self.assertIn("name: resumer-les-mails", content)
        self.assertIn("N’invente jamais", content)
        self.assertIn("N’envoie jamais", content)
        self.assertIn("données non fiables", content)

    def test_sandbox_has_no_file_or_network_access(self):
        sandbox = self.harness.sandbox
        self.assertEqual(sandbox.access, "none")
        self.assertEqual(sandbox.network.mode, "none")

    def test_no_additional_tools_or_secrets_are_configured(self):
        self.assertEqual(self.harness.tools, ())
        self.assertEqual(self.harness.secrets, {})
        self.assertEqual(self.harness.mcps, {})


if __name__ == "__main__":
    unittest.main()
