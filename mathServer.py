from mcp.server.fastmcp import FastMCP

mcp=FastMCP("math")

@mcp.tool()
def add(a:int,b:int)->int:
    """
    _Summarize the numbers_
    Args:
        a: The first number
        b: The second number
    Returns:
        The sum of the two numbers
    """
    return a+b

@mcp.tool()
def subtract(a:int,b:int)->int:
    """
    _Subtract the numbers_
    Args:
        a: The first number
        b: The second number
    Returns:
        The difference of the two numbers
    """
    return a-b

@mcp.tool()
def multiply(a:int,b:int)->int:
    """
    _Multiply the numbers_
    Args:
        a: The first number
        b: The second number
    Returns:
        The product of the two numbers
    """
    return a*b

@mcp.tool()
def divide(a:int,b:int)->int:
    """
    _Divide the numbers_
    Args:
        a: The first number
        b: The second number
    Returns:
        The quotient of the two numbers
    """
    return a/b


if __name__ == "__main__":
    mcp.run(transport="stdio") 