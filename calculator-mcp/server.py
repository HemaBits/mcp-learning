
from fastmcp import FastMCP

mcp = FastMCP("Calculator")

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract b from a."""
    return a - b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: int, b: int) -> float:
    """Divide a by b."""
    if b == 0:
        return "Cannot divide by zero"
    return a / b

    # ---------------- RESOURCE ----------------

@mcp.resource("info://version")
def version() -> str:
    """Returns the calculator server version."""
    return "Calculator MCP Server v1.0"

@mcp.resource("info://developer")
def developer() -> str:
    """Returns the developer name."""
    return "Hema Rangappa"


@mcp.resource("info://company")
def company() -> str:
    """Returns the company name."""
    return "HKR"


@mcp.resource("math://square/{number}")
def square(number: int) -> str:
    """Returns the square of a number."""
    return f"The square of {number} is {number * number}"

@mcp.prompt()
def greet(name: str) -> str:
    """Generate a greeting prompt."""
    return f"Say hello to {name} and welcome them to the Calculator MCP Server."


@mcp.resource("student://details")
def student_details() -> str:
    """Read student details from a file."""

    with open("student.txt", "r") as file:
        return file.read()

if __name__ == "__main__":
    mcp.run()

