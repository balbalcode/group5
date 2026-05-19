from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.core.database import get_db
from app.modules.news.schema import NewsCreate, NewsUpdate, NewsResponse
from app.modules.news import service

router = APIRouter(prefix="/news", tags=["News"])


@router.get("/", response_model=List[NewsResponse])
def list_news(db: Session = Depends(get_db)):
    return service.get_all_news(db)


@router.get("/{news_id}", response_model=NewsResponse)
def get_news(news_id: UUID, db: Session = Depends(get_db)):
    return service.get_news_by_id(db, news_id)


@router.post("/", response_model=NewsResponse, status_code=201)
def create_news(data: NewsCreate, db: Session = Depends(get_db)):
    return service.create_news(db, data)


@router.put("/{news_id}", response_model=NewsResponse)
def update_news(news_id: UUID, data: NewsUpdate, db: Session = Depends(get_db)):
    return service.update_news(db, news_id, data)


@router.delete("/{news_id}")
def delete_news(news_id: UUID, db: Session = Depends(get_db)):
    return service.delete_news(db, news_id)
