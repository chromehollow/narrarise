from fastapi import FastAPI
from app.db.database import Base, engine
from app.ingest.news_ingest import ingest_news

app = FastAPI(
    title="NarraRise API",
    description="Backend for NarraRise – real-time narrative intelligence.",
    version="0.1.0",
)

# Create all DB tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"service": "NarraRise API", "status": "ok"}

@app.post("/ingest/news")
def ingest_news_endpoint():
    count = ingest_news()
    return {"inserted": count}
