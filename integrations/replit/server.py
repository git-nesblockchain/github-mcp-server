"""Read-only NESBLOCKCHAIN MCP development server; no external credentials."""
import os
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from mcp.server.transport_security import TransportSecuritySettings

# Keep DNS-rebinding protection on: explicitly list the development host if needed.
host = os.environ.get("MCP_BIND_HOST", "127.0.0.1")
port = int(os.environ.get("PORT", "8000"))
allowed_hosts = ["127.0.0.1:*", "localhost:*"]
allowed_origins = ["http://127.0.0.1:*", "http://localhost:*"]
domain = os.environ.get("REPLIT_DEV_DOMAIN", "")
if domain:
    allowed_hosts.append(domain)
    allowed_origins.append("https://" + domain)

mcp = FastMCP(
    "NESBLOCKCHAIN MCP",
    instructions="Read-only demonstration. No private system is connected.",
    host=host,
    port=port,
    streamable_http_path="/mcp",
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=allowed_hosts,
        allowed_origins=allowed_origins,
    ),
)

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False))
def nes_status() -> dict:
    """Return the development server status, not the status of external systems."""
    return {"service": "NESBLOCKCHAIN MCP", "status": "ready", "transport": "streamable-http", "mode": "read-only-demo", "external_connections": []}

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False))
def nes_capabilities() -> dict:
    """List supported tools and report which external integrations are not connected."""
    return {"tools": ["nes_status", "nes_capabilities"], "not_connected": ["GitHub", "NES NAS", "Microsoft Graph", "Cloudflare"], "authentication": "none; public demo data only"}

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
