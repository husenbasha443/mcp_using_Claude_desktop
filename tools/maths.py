"""
Math tools for Claude MCP server.

Provides basic arithmetic operations.
"""

def register(app):
    """Register math tools with the MCP app."""

    @app.tool()
    def add(first_number: int, second_number: int) -> int:
        """Add two integers."""
        return first_number + second_number

    @app.tool()
    def multiply(first_number: int, second_number: int) -> int:
        """Multiply two integers."""
        return first_number * second_number
