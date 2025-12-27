from mcp.server.fastmcp import FastMCP

from tools import maths, ddg, wiki, arxiv, airbnb

app = FastMCP("Claude MCP Server")

maths.register(app)
ddg.register(app)
wiki.register(app)
arxiv.register(app)
airbnb.register(app)

if __name__ == "__main__":
    app.run()
