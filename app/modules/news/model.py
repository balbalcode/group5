from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base
import uuid


# Junction table for News <-> Tags (many-to-many)
news_tags = Table(
    "news_tags",
    Base.metadata,
    Column("news_id", UUID(as_uuid=True), ForeignKey("news.id")),
    Column("tag_id", UUID(as_uuid=True), ForeignKey("tags.id")),
)


class News(Base):
    __tablename__ = "news"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # One news belongs to one category
    category = relationship("Category", back_populates="news")

    # One news can have many tags
    tags = relationship("Tag", secondary=news_tags)
