from fastmcp import FastMCP
import os



# Create server
mcp = FastMCP("My Remote MCP Server")

# ------------------------
# TOOL 1
# ------------------------
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# ------------------------
# TOOL 2
# ------------------------
@mcp.tool()
def greet(name: str) -> str:
    """Greet a person"""
    return f"Hello, {name}!"

# ------------------------
# RESOURCE
# ------------------------
@mcp.resource("file://data")
def get_data():
    return {"message": "This is local resource data"}

# ------------------------
# RUN SERVER
# ------------------------
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)