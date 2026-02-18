"""
MCP Server

Exposes financial data tools to Mistral via the Model Context Protocol.
Run as a subprocess alongside the main app.
"""

from mcp.server import Server
from mcp.server.stdio import stdio_server
from tools_budget import get_transactions, categorize_spend, flag_anomalies, compare_months

server = Server("vaultmind-mcp")

server.add_tool(get_transactions)
server.add_tool(categorize_spend)
server.add_tool(flag_anomalies)
server.add_tool(compare_months)

if __name__ == "__main__":
    import asyncio
    asyncio.run(stdio_server(server))
