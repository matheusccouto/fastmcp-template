"""FastMCP server entrypoint."""

from fastmcp import FastMCP

mcp = FastMCP("fastmcp-template")


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two integers and return their sum."""
    return a + b


def main() -> None:
    """Run the MCP server."""
    mcp.run()


if __name__ == "__main__":
    main()
