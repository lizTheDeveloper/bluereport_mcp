## Blue Report Plan (Short)

- Add scraper module `blue_report.py` with:
  - `fetch_feed_html(feed)` to GET feed pages
  - `parse_top_stories(html, limit)` resilient parser
  - `get_top_stories(feed, limit)` API returning dicts
- Extend `server.py` with MCP tools:
  - `blue_report_top` (feed switch)
  - `blue_report_daily`, `blue_report_hourly`, `blue_report_weekly`
- Update dependencies: `httpx`, `beautifulsoup4` in `pyproject.toml`
- Verify via uv run; then integration test via MCP client
- Optional: add Puppeteer visual checks for three URLs and capture screenshots


