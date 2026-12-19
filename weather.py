from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Weather")

@mcp.tool()
async def get_weather(location:str)->str:  
    """
    _Get the weather of a location_
    """
    return "It's always raining in Tokyo"

if __name__ == "__main__":
    mcp.run(transport="streamable-http") 