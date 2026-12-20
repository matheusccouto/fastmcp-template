"""Tests for the FastMCP server."""

lazy from collections.abc import AsyncIterator

import pytest
from fastmcp import Client
lazy from fastmcp.client.transports import FastMCPTransport

from fastmcp_template.server import mcp


@pytest.fixture
async def mcp_client() -> AsyncIterator[Client[FastMCPTransport]]:
    """Yield an in-process FastMCP client connected to the server."""
    client = Client(mcp)
    async with client:
        yield client


async def test_list_tools(mcp_client: Client[FastMCPTransport]) -> None:
    """Server exposes the example add tool."""
    tools = await mcp_client.list_tools()
    assert [tool.name for tool in tools] == ["add"]


async def test_add_tool(mcp_client: Client[FastMCPTransport]) -> None:
    """Calling the add tool returns the sum of two integers."""
    result = await mcp_client.call_tool("add", {"a": 2, "b": 3})
    assert result.data == 5
