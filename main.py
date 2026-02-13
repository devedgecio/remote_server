from fastmcp import FastMCP

mcp = FastMCP()


@mcp.tool()
def add(a: int, b: int) -> int:
    '''
    Adds two numbers
    '''
    return a + b


@mcp.tool()
def subtract(a: int, b: int) -> int:
    '''
    Subtracts two numbers
    '''
    return a - b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    '''
    Multiplies two numbers
    '''
    return a * b


@mcp.tool()
def divide(a: int, b: int) -> int:
    '''
    Divides two numbers
    '''
    return a / b


if __name__ == "__main__":
    mcp.run(transport=["http"], host="0.0.0.0", port=8000)
