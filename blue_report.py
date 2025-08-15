from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, List, Optional
from urllib.parse import urlparse

import httpx
from bs4 import BeautifulSoup, Tag


BASE_URL_DAY = "https://theblue.report/"
BASE_URL_HOUR = "https://theblue.report/hour/"
BASE_URL_WEEK = "https://theblue.report/week/"


@dataclass
class BlueReportStory:
    rank: Optional[int]
    title: str
    url: str
    source_domain: Optional[str]


def _get_feed_url(feed: str) -> str:
    normalized = feed.strip().lower()
    if normalized in {"day", "daily", "today", "d"}:
        return BASE_URL_DAY
    if normalized in {"hour", "hourly", "h"}:
        return BASE_URL_HOUR
    if normalized in {"week", "weekly", "w"}:
        return BASE_URL_WEEK
    raise ValueError(
        f"Unsupported feed '{feed}'. Use one of: 'day', 'hour', 'week'."
    )


def fetch_feed_html(feed: str, timeout_seconds: float = 10.0) -> str:
    url = _get_feed_url(feed)
    headers = {
        "User-Agent": (
            "BlueReportMCP/0.1 (+https://theblue.report/) Python-httpx"
        )
    }
    with httpx.Client(headers=headers, timeout=timeout_seconds, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.text


def _iter_rank_title_candidates(soup: BeautifulSoup) -> Iterable[tuple[Optional[int], str, Tag]]:
    rank_regex = re.compile(r"^(\d+)\.?\s+(.*)")

    # Look for typical containers
    for element in soup.find_all(["h1", "h2", "h3", "h4", "p", "li", "div"]):
        text = element.get_text(strip=True)
        if not text:
            continue
        match = rank_regex.match(text)
        if match:
            try:
                rank = int(match.group(1))
            except ValueError:
                rank = None
            title = match.group(2).strip()
            if title:
                yield rank, title, element


def _find_external_link_near(element: Tag) -> Optional[Tag]:
    # Check immediate descendants first
    direct_link = element.find("a", href=True)
    if direct_link and _is_external(direct_link.get("href", "")):
        return direct_link

    # Walk a few following siblings to find an external link
    steps_checked = 0
    sibling: Optional[Tag] = element.next_sibling  # type: ignore[assignment]
    while sibling is not None and steps_checked < 10:
        if isinstance(sibling, Tag):
            link = sibling.find("a", href=True)
            if link and _is_external(link.get("href", "")):
                return link
        sibling = sibling.next_sibling  # type: ignore[assignment]
        steps_checked += 1

    # Fallback: any subsequent anchor in the document order
    candidate = element.find_next("a", href=True)
    if candidate and _is_external(candidate.get("href", "")):
        return candidate
    return None


def _is_external(href: str) -> bool:
    if not href:
        return False
    if href.startswith("/"):
        return False
    if "theblue.report" in href:
        return False
    return href.startswith("http://") or href.startswith("https://")


def parse_top_stories(html: str, limit: int = 10) -> List[BlueReportStory]:
    soup = BeautifulSoup(html, "html.parser")

    stories: List[BlueReportStory] = []
    seen_urls: set[str] = set()

    for rank, title, container in _iter_rank_title_candidates(soup):
        link = _find_external_link_near(container)
        if not link:
            continue

        url = link.get("href", "").strip()
        if not url or url in seen_urls:
            continue

        netloc = urlparse(url).netloc
        source_domain: Optional[str] = netloc or None
        link_text = link.get_text(strip=True)
        final_title = link_text if link_text else title
        stories.append(BlueReportStory(rank=rank, title=final_title, url=url, source_domain=source_domain))
        seen_urls.add(url)

        if len(stories) >= limit:
            break

    return stories


def get_top_stories(feed: str, limit: int = 10) -> list[dict]:
    html = fetch_feed_html(feed)
    parsed = parse_top_stories(html, limit=limit)
    return [
        {
            "rank": story.rank,
            "title": story.title,
            "url": story.url,
            "source_domain": story.source_domain,
        }
        for story in parsed
    ]


