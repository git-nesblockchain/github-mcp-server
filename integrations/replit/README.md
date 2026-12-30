# NESBLOCKCHAIN MCP (Replit development)

This isolated Python integration uses FastMCP from the official Python MCP SDK.
It does not modify the original Go GitHub MCP server, expose credentials, or
connect private services. Only two read-only demo tools are provided.

## Local test (Python 3.12)
```sh
cd integrations/replit
python -m pip install -r requirements.txt
python server.py
# From a second terminal:
python smoke_test.py
```

## Replit
Import the existing GitHub repository and select this development branch.
Verify your account has a free allowance and no paid usage before starting.
Choose Python 3.12; install the above requirements from the shell.
Set the Run command to:
```sh
cd integrations/replit && MCP_BIND_HOST=0.0.0.0 python server.py
```
The server uses PORT (default 8000) and trusts the REPLIT_DEV_DOMAIN hostname
if supplied by Replit. Keep DNS rebinding protection enabled. Use the
development preview only; do not publish or enable paid deployment.
Run smoke_test.py against the preview HTTPS URL ending in /mcp.
No database, paid integration, or AI API is needed.

## ChatGPT
For a temporary public demo, enter the verified HTTPS preview URL ending in
/mcp in the custom MCP server settings if workspace policy permits. Only
static public demo data is exposed; no authentication is needed for this
demo. Do not use this server for private data. For private backends, add
proper OAuth authorization and scoped tokens or use an approved Secure MCP
Tunnel before connecting NAS, GitHub, Graph, or Cloudflare. Do not store
credentials in source code. No remote connection is implied by a local test.
