from mistralai import agents

GMAIL_READ_TOOLS = frozenset({
    "get_thread",
    "search_threads",
})
GMAIL_APPROVAL_TOOLS = frozenset({
    "create_draft",
})
GMAIL_SEND_TOOLS = frozenset({
    "send_draft",
    "send_email",
})


def gmail_tool_ids(tools: frozenset[str]) -> tuple[str, ...]:
    return tuple(f"connector_gmail.{tool}" for tool in sorted(tools))


MAILO_PERMISSION_POLICY = agents.PermissionPolicy(
    default="deny",
    rules=(
        agents.PermissionRule(
            tools=gmail_tool_ids(GMAIL_SEND_TOOLS),
            decision="deny",
        ),
        agents.PermissionRule(
            tools=gmail_tool_ids(GMAIL_APPROVAL_TOOLS),
            decision="ask",
        ),
        agents.PermissionRule(
            tools=gmail_tool_ids(GMAIL_READ_TOOLS),
            decision="allow",
        ),
        agents.PermissionRule(
            tools=("skill.read",),
            decision="allow",
        ),
    ),
)
