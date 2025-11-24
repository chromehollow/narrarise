from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base

class NewsArticle(Base):
    __tablename__ = "news_articles"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, index=True)
    title = Column(String, index=True)
    summary = Column(Text)
    link = Column(String)
    published = Column(DateTime, default=datetime.utcnow)
    raw_json = Column(Text)  # store full API payload
