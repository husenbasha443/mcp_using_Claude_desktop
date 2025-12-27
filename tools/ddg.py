"""
DuckDuckGo search tool for Claude MCP server.
"""

from duckduckgo_search import DDGS

def register(app):
    @app.tool()
    def ddg_search(query: str, max_results: int = 5):
        """DuckDuckGo search"""
        with DDGS() as ddgs:
            return list(ddgs.text(query, max_results=max_results))
