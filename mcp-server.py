from mcp.server.fastmcp import FastMCP

mcp = FastMCP("HelloMCP", instructions="Demo MCP server with hello/add tools.")

@mcp.tool()
def hello(name: str = "World") -> str:
    """Say hello to someone."""
    return f"Hello, {name}!"

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

if __name__ == "__main__":
    # Run with default transport (suitable for Claude via stdio)
    mcp.run()