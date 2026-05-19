from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
from uuid import UUID

from app.modules.news.model import News
from app.modules.news.schema import NewsCreate, NewsUpdate
from app.modules.categories.model import Category
from app.modules.tags.model import Tag


def get_all_news(db: Session) -> List[News]:
    return db.query(News).all()


def get_news_by_id(db: Session, news_id: UUID) -> News:
    news = db.query(News).filter(News.id == news_id).first()
    if not news:
        raise HTTPException(status_code=404, detail="News not found")
    return news


def create_news(db: Session, data: NewsCreate) -> News:
    # Check that the category exists
    category = db.query(Category).filter(Category.id == data.category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    # Fetch all tags by the given IDs
    tags = db.query(Tag).filter(Tag.id.in_(data.tag_ids)).all()
    if len(tags) != len(data.tag_ids):
        raise HTTPException(status_code=404, detail="One or more tags not found")

    news = News(
        title=data.title,
        content=data.content,
        category_id=data.category_id,
        tags=tags,
    )
    db.add(news)
    db.commit()
    db.refresh(news)
    return news


def update_news(db: Session, news_id: UUID, data: NewsUpdate) -> News:
    news = db.query(News).filter(News.id == news_id).first()
    if not news:
        raise HTTPException(status_code=404, detail="News not found")

    if data.title is not None:
        news.title = data.title
    if data.content is not None:
        news.content = data.content
    if data.category_id is not None:
        category = db.query(Category).filter(Category.id == data.category_id).first()
        if not category:
            raise HTTPException(status_code=404, detail="Category not found")
        news.category_id = data.category_id
    if data.tag_ids is not None:
        tags = db.query(Tag).filter(Tag.id.in_(data.tag_ids)).all()
        if len(tags) != len(data.tag_ids):
            raise HTTPException(status_code=404, detail="One or more tags not found")
        news.tags = tags  # replace all existing tags

    db.commit()
    db.refresh(news)
    return news


def delete_news(db: Session, news_id: UUID) -> dict:
    news = db.query(News).filter(News.id == news_id).first()
    if not news:
        raise HTTPException(status_code=404, detail="News not found")

    db.delete(news)
    db.commit()
    return {"message": f"News {news_id} deleted successfully"}
