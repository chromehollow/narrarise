import feedparser
from typing import List, Dict
from app.config.rss_feeds import ALL_RSS

def fetch_headlines() -> List[Dict]:
    results = []

    for url in ALL_RSS:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                results.append({
                    "source": feed.feed.get("title", "Unknown Source"),
                    "title": entry.get("title", ""),
                    "summary": entry.get("summary", ""),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", ""),
                })
        except Exception as e:
            print(f"Error fetching {url}: {e}")

    return results
