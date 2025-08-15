## Requirements

- Environment
  - macOS (Darwin 24.6.0)
  - Python 3.11 (use uv to provision)
  - uv package manager

- Python Dependencies
  - fastmcp

- Features
  - MCP server exposing tools:
    - `add(first_addend: float, second_addend: float) -> float`
    - `multiply(first_factor: float, second_factor: float) -> float`
  - Centralized logging module with JSON/text modes; configurable via `LOG_LEVEL`, `LOG_FORMAT`.

- Run
  - `uv run --python 3.11 fastmcp run /Users/annhoward/src/bluereport_mcp/server.py:mcp --transport stdio`
  - Logs: set `LOG_LEVEL=DEBUG` and `LOG_FORMAT=json` as needed.


