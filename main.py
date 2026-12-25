from pathlib import Path

from mistralai import agents

from policy import MAILO_PERMISSION_POLICY

ROOT = Path(__file__).resolve().parent

agent = agents.Agent(
    model="mistral-large-latest",
    name="mailo",
    description="Résume les e-mails Gmail et prépare des brouillons sans jamais les envoyer.",
    instructions=(ROOT / "instructions.md").read_text(encoding="utf-8"),
    max_iterations=12,
    builtins=agents.Builtins(subagents=False),
    environment=agents.BashkitSandbox(
        access="none",
        network=agents.Network.none(),
    ),
    connectors=[
        agents.connector(
            "gmail",
            credentials_name="default",
            auto_auth=False,
        ),
    ],
    skills=[
        agents.LocalSkillBundle.from_directory(
            ROOT / "skills" / "resumer-les-mails",
        ),
    ],
    permission_policy=MAILO_PERMISSION_POLICY,
)
