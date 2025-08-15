# Blue Report MCP Server

A Model Context Protocol (MCP) server that provides access to top stories from [The Blue Report](https://theblue.report/), a progressive news aggregation site. This server exposes tools to fetch daily, hourly, and weekly top stories through a simple HTTP scraper.

## Features

- **Three Feed Types**: Daily, hourly, and weekly top stories
- **Structured Data**: Returns stories with rank, title, URL, and source domain
- **FastMCP Framework**: Built with FastMCP for easy integration
- **Centralized Logging**: JSON and text logging with configurable levels
- **UV Environment Management**: Uses UV for dependency management

## Quick Start

### Prerequisites

- Python 3.11+
- [UV package manager](https://docs.astral.sh/uv/getting-started/installation/)
- Git

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/lizTheDeveloper/bluereport_mcp.git
   cd bluereport_mcp
   ```

2. **Install dependencies**:
   ```bash
   uv sync
   ```

3. **Test the server**:
   ```bash
   uv run --python 3.11 fastmcp run server.py:mcp --transport stdio
   ```

## MCP Client Configuration

### For Cursor IDE

Add the following configuration to your `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "blue-report": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/your/bluereport_mcp",
        "run",
        "--python",
        "3.11",
        "fastmcp",
        "run",
        "server.py:mcp",
        "--transport",
        "stdio"
      ]
    }
  }
}
```

**Important**: Replace `/path/to/your/bluereport_mcp` with the actual path to your cloned repository.

### For Other MCP Clients

The server can be configured with any MCP client using the stdio transport:

```json
{
  "command": "uv",
  "args": [
    "--directory",
    "/path/to/bluereport_mcp",
    "run",
    "--python",
    "3.11",
    "fastmcp",
    "run",
    "server.py:mcp",
    "--transport",
    "stdio"
  ]
}
```

## Available Tools

### Blue Report Tools

#### `blue_report_top`
Main tool for fetching stories with feed selection.

**Parameters**:
- `feed` (string): Feed type - "day", "hour", or "week" (default: "day")
- `limit` (integer): Number of stories to return (default: 10, max: 50)

**Example**:
```python
# Get 5 daily stories
result = await client.call_tool("blue_report_top", {
    "feed": "day",
    "limit": 5
})
```

#### `blue_report_daily`
Convenience tool for daily top stories.

**Parameters**:
- `limit` (integer): Number of stories to return (default: 10)

#### `blue_report_hourly`
Convenience tool for hourly top stories.

**Parameters**:
- `limit` (integer): Number of stories to return (default: 10)

#### `blue_report_weekly`
Convenience tool for weekly top stories.

**Parameters**:
- `limit` (integer): Number of stories to return (default: 10)

### Demo Tools

#### `add`
Add two numbers together.

**Parameters**:
- `first_addend` (float): First number
- `second_addend` (float): Second number

#### `multiply`
Multiply two numbers together.

**Parameters**:
- `first_factor` (float): First number
- `second_factor` (float): Second number

## Response Format

All Blue Report tools return stories in the following format:

```json
[
  {
    "rank": 1,
    "title": "Story Title with source domain and engagement metrics",
    "url": "https://example.com/story-url",
    "source_domain": "example.com"
  }
]
```

## Development

### Project Structure

```
bluereport_mcp/
├── server.py              # Main MCP server
├── blue_report.py         # Blue Report scraper
├── logging_config.py      # Centralized logging
├── pyproject.toml         # Project configuration
├── plans/                 # Project planning docs
├── devlog/               # Development logs
└── README.md             # This file
```

### Running in Development

1. **Start the server**:
   ```bash
   uv run --python 3.11 fastmcp run server.py:mcp --transport stdio
   ```

2. **Test with MCP Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector uv --directory /path/to/bluereport_mcp run --python 3.11 fastmcp run server.py:mcp --transport stdio
   ```

3. **Run tests**:
   ```bash
   uv run --python 3.11 python -c "from blue_report import get_top_stories; print(get_top_stories('day', limit=3))"
   ```

### Environment Variables

- `LOG_LEVEL`: Set logging level (DEBUG, INFO, WARNING, ERROR)
- `LOG_FORMAT`: Set log format ("json" or "text")

### Dependencies

- `fastmcp`: MCP server framework
- `httpx`: HTTP client for web scraping
- `beautifulsoup4`: HTML parsing
- `uv`: Package management

## Security Considerations

⚠️ **Important**: This server is designed for local development and personal use. For production deployment, review the security remediation plan in `plans/security_remediation_plan.md`.

Key security considerations:
- External data ingestion without validation
- HTML parsing without sanitization
- No rate limiting or input validation
- Network security gaps

## Troubleshooting

### Common Issues

1. **"No tools available" error**:
   - Ensure the server path in MCP configuration is correct
   - Verify Python 3.11 is available
   - Check that all dependencies are installed

2. **Import errors**:
   - Run `uv sync` to install dependencies
   - Verify Python version with `python --version`

3. **Connection issues**:
   - Restart your MCP client (Cursor, etc.)
   - Check that the server is running with stdio transport

### Debug Mode

Enable debug logging:
```bash
LOG_LEVEL=DEBUG uv run --python 3.11 fastmcp run server.py:mcp --transport stdio
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source. See the repository for license details.

## Support

For issues and questions:
- Check the troubleshooting section above
- Review the security remediation plan for production use
- Open an issue on GitHub

## Acknowledgments

- [The Blue Report](https://theblue.report/) for providing the news aggregation service
- [FastMCP](https://github.com/jlowin/fastmcp) for the MCP framework
- [UV](https://docs.astral.sh/uv/) for fast Python package management
