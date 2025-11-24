from fastapi import FastAPI
from app.services.news_service import fetch_headlines

app = FastAPI(
    title="NarraRise API",
    description="Backend for NarraRise – real-time narrative intelligence.",
    version="0.1.0",
)

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "NarraRise API"}

@app.get("/news/latest")
def get_latest_news():
    headlines = fetch_headlines()
    return {"count": len(headlines), "news": headlines}
