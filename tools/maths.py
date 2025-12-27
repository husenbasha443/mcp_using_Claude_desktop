def register(app):
    @app.tool()
    def add(a: int, b: int) -> int:
        """Add two numbers"""
        return a + b

    @app.tool()
    def multiply(a: int, b: int) -> int:
        """Multiply two numbers"""
        return a * b
