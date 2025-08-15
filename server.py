import os
from typing import Optional

from fastmcp import FastMCP
from typing import Literal

from logging_config import init_logging
from blue_report import get_top_stories


# Initialize module logger
logger = init_logging(__name__)


mcp = FastMCP(name="BlueReport FastMCP Demo")


def _get_blue_report_stories(feed: str, limit: int) -> list[dict]:
    """Internal function to get Blue Report stories."""
    stories = get_top_stories(feed, limit)
    logger.info("Fetched Blue Report stories", extra={"feed": feed, "count": len(stories)})
    return stories

@mcp.tool
def blue_report_top(feed: Literal["day", "hour", "week"] = "day", limit: int = 10) -> list[dict]:
    """Fetch top stories from The Blue Report. Feed options: day, hour, week."""
    return _get_blue_report_stories(feed, limit)


@mcp.tool
def blue_report_daily(limit: int = 10) -> list[dict]:
    """Daily top stories from The Blue Report."""
    return _get_blue_report_stories("day", limit)


@mcp.tool
def blue_report_hourly(limit: int = 10) -> list[dict]:
    """Hourly top stories from The Blue Report."""
    return _get_blue_report_stories("hour", limit)


@mcp.tool
def blue_report_weekly(limit: int = 10) -> list[dict]:
    """Weekly top stories from The Blue Report."""
    return _get_blue_report_stories("week", limit)


if __name__ == "__main__":
    # Respect LOG_LEVEL from environment if provided
    env_log_level: Optional[str] = os.getenv("LOG_LEVEL")
    if env_log_level:
        logger.setLevel(env_log_level.upper())

    # Default transport is stdio; make it explicit for clarity
    mcp.run(transport="stdio")


