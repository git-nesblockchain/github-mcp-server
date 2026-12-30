"""Protocol-level smoke test against a running server."""
import asyncio
import json
import sys
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

async def main():
    url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/mcp"
    async with streamablehttp_client(url) as (read, write, _):
        async with ClientSession(read, write) as session:
            initialized = await session.initialize()
            assert initialized.serverInfo.name == "NESBLOCKCHAIN MCP"
            tools = await session.list_tools()
            assert {tool.name for tool in tools.tools} == {"nes_status", "nes_capabilities"}
            for name in ("nes_status", "nes_capabilities"):
                result = await session.call_tool(name, {})
                assert not result.isError, name
                payload = result.structuredContent
                if payload is None:
                    payload = json.loads(result.content[0].text)
                if name == "nes_status":
                    assert payload["status"] == "ready"
                    assert payload["external_connections"] == []
                else:
                    assert payload["tools"] == ["nes_status", "nes_capabilities"]
                print(name, payload)
            print("PASS: initialize, tools/list, tools/call")

if __name__ == "__main__":
    asyncio.run(main())
