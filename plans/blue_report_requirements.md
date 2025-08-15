## Blue Report Requirements

- Objective
  - Provide FastMCP tools to fetch and parse top stories from The Blue Report feeds:
    - Daily: `https://theblue.report/`
    - Hourly: `https://theblue.report/hour/`
    - Weekly: `https://theblue.report/week/`

- Functional Requirements
  - Tool: `blue_report_top(feed: Literal["day","hour","week"] = "day", limit: int = 10) -> list[dict]`
    - Returns list of stories with: `rank` (int|None), `title` (str), `url` (str), `source_domain` (str|None)
  - Convenience tools:
    - `blue_report_daily(limit: int = 10)`
    - `blue_report_hourly(limit: int = 10)`
    - `blue_report_weekly(limit: int = 10)`
  - Use simple HTTP GET (no JS) and parse semantic HTML.

- Non-Functional Requirements
  - Centralized logging with JSON/text formats; configurable via `LOG_LEVEL`, `LOG_FORMAT`.
  - Robust parsing tolerant to small HTML changes; avoid site-specific brittle selectors.
  - Respect reasonable timeouts and provide descriptive error messages.
  - Python 3.11; environment managed by `uv`.

- Tech Choices
  - HTTP client: `httpx` (sync)
  - HTML parsing: `beautifulsoup4` with built-in `html.parser`
  - FastMCP for MCP server/tools

- Environment
  - Add dependencies in `pyproject.toml`.
  - Run commands:
    - `source /Users/annhoward/src/bluereport_mcp/.env && uv run --python 3.11 fastmcp run /Users/annhoward/src/bluereport_mcp/server.py:mcp --transport stdio`

- Output Schema Example
```json
[
  {
    "rank": 1,
    "title": "DC man accused of throwing sandwich at federal officer released from custody",
    "url": "https://wusa9.com/...",
    "source_domain": "wusa9.com"
  }
]
```

- Notes
  - Pages provide three lists; we extract primary ranked items only.
  - If parsing fails to resolve rank, set it to null but still include title/url.


