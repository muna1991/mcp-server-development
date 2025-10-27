import asyncio
import os
from langchain_ollama import ChatOllama
from mcp_use import MCPAgent, MCPClient

async def main():
    # Make sure the path to your server is correct
    weather_server_path = os.path.join(
        os.path.dirname(__file__),
        "servers",
        "weather_server.py"
    )

    # Configuration dictionary for MCPClient
    config = {
        "mcpServers": {
            "weather": {
                "command": "/Users/m.mahapatra/mcp-server-development/.venv/bin/python",
                "args": ["/Users/m.mahapatra/mcp-server-development/MCP_server_Local_Agent/servers/weather_server.py"],
            }
        }
    }

    # Create MCPClient from dictionary
    client = MCPClient.from_dict(config)

    # Create LLM
    llm = ChatOllama(
        base_url="http://localhost:11434",
        model="qwen3:8b"
    )

    # Create agent with the client
    agent = MCPAgent(
        llm=llm,
        client=client,
        max_steps=30,
        use_server_manager=True  # optional if you want server management
    )

    # Run the query
    result = await agent.run(
        "What's the weather in New York and the 3-day forecast?"
    )

    print(f"\nResult: {result}")

if __name__ == "__main__":
    asyncio.run(main())
