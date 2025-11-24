import requests
import feedparser
from datetime import datetime
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.db.models import NewsArticle

# --------------------------
# 🔥 Unified RSS sources
# --------------------------
RSS_FEEDS = [
    # Crypto-specific
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://cointelegraph.com/rss",
    "https://decrypt.co/feed",

    # General finance
    "https://finance.yahoo.com/news/rssindex",
    "https://www.reuters.com/finance/rss",  # fallback if needed
]

# --------------------------
# Helper: convert published date safely
# --------------------------
def parse_date(entry):
    try:
        if "published_parsed" in entry and entry.published_parsed:
            return datetime(*entry.published_parsed[:6])
    except:
        pass
    return datetime.utcnow()


# --------------------------
# 🔥 Fetch + Normalize Feed
# --------------------------
def fetch_all_feeds():
    articles = []

    for url in RSS_FEEDS:
        try:
            feed = feedparser.parse(url)

            for entry in feed.entries:
                articles.append({
                    "source": feed.feed.get("title", "Unknown Source"),
                    "title": entry.get("title", ""),
                    "summary": entry.get("summary", ""),
                    "link": entry.get("link", ""),
                    "published": parse_date(entry)
                })
        except Exception as e:
            print(f"[ERROR] Failed parsing RSS {url}: {e}")

    return articles


# --------------------------
# 🔥 Ingest into Database
# --------------------------
def ingest_news():
    db: Session = SessionLocal()
    new_count = 0

    articles = fetch_all_feeds()

    for art in articles:
        # Skip if link already exists
        exists = db.query(NewsArticle).filter(NewsArticle.link == art["link"]).first()
        if exists:
            continue

        row = NewsArticle(
            source=art["source"],
            title=art["title"],
            summary=art["summary"],
            link=art["link"],
            published=art["published"]
        )
        db.add(row)
        new_count += 1

    db.commit()
    db.close()
    return new_count
