from mcp.server.mcpserver import MCPServer

# 1. Initialize the MCP Server
mcp = MCPServer("weather")

# 2. Define a Tool that the LLM can call
@mcp.tool()
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return f"The weather in {city} is 28\u00b0C and sunny."

# 3. Start the MCP Server
if __name__ == "__main__":
    mcp.run()
