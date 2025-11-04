import asyncio

from agents import Agent, HostedMCPTool, Runner


async def main() -> None:

    mcp = HostedMCPTool(
        tool_config={
            "type": "mcp",
            "server_label": "taskmcp",
            "server_url": "https://c24b86ecb99f.ngrok-free.app/mcp",
            "require_approval": "never",
        }
    )

    agent = Agent(
        name="Assistant",
        tools=[mcp],
    )

    result = await Runner.run(agent, "list all tasks, show as list")
    print(result.final_output)


asyncio.run(main())
