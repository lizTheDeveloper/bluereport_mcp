## MCP Server Quickstart Plan

- Goal: Minimal FastMCP server exposing `add` and `multiply` with centralized logging and uv-managed environment.

- Steps:
  - Initialize uv-managed project via `pyproject.toml` with `fastmcp` dependency (Python 3.11).
  - Implement `logging_config.py` for centralized JSON/text logging.
  - Implement `server.py` with two tools: `add`, `multiply`; run via stdio.
  - Provide uv run commands for development and integration.
  - Document requirements in `plans/requirements.md` and record progress in `devlog/mcp_quickstart.md`.

- Run Commands (dev):
  - `source /Users/annhoward/src/bluereport_mcp/.env && uv run --python 3.11 fastmcp run /Users/annhoward/src/bluereport_mcp/server.py:mcp --transport stdio`
  - Alternative: `source /Users/annhoward/src/bluereport_mcp/.env && uv run --python 3.11 python /Users/annhoward/src/bluereport_mcp/server.py`


