from groq import Groq
import asyncio
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client
import config.env_config as env


class MCPClient:
    def __init__(self, url: str):
        self.url = url

    async def _run_with_session(self, callback):
        async with streamable_http_client(self.url) as (read_stream, write_stream, _):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                return await callback(session)

    def list_tools(self):
        async def _list(session):
            result = await session.list_tools()
            tools = []
            for tool in result.tools:
                tools.append(
                    {
                        "type": "function",
                        "function": {
                            "name": tool.name,
                            "description": tool.description or "",
                            "parameters": tool.inputSchema
                            or {"type": "object", "properties": {}},
                        },
                    }
                )
            return tools

        return asyncio.run(self._run_with_session(_list))

    def call_tool(self, name: str, arguments: dict):
        async def _call(session):
            result = await session.call_tool(name, arguments)
            if result.structuredContent is not None:
                return result.structuredContent

            text_chunks = []
            for chunk in result.content:
                if getattr(chunk, "type", "") == "text" and hasattr(chunk, "text"):
                    text_chunks.append(chunk.text)
            return "\n".join(text_chunks) if text_chunks else str(result)

        return asyncio.run(self._run_with_session(_call))

def get_mcp_client():
    mcp_client = MCPClient("http://localhost:8080/mcp")
    tools = mcp_client.list_tools()
    client = Groq(api_key=env.EnvConfig().get_groq_api_key())
    
    return client, tools, mcp_client
    