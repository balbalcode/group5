from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.core.database import get_db
from app.modules.tags.schema import TagCreate, TagResponse
from app.modules.tags import service

router = APIRouter(prefix="/tags", tags=["Tags"])


@router.get("/", response_model=List[TagResponse])
def list_tags(db: Session = Depends(get_db)):
    return service.get_all_tags(db)


@router.get("/{tag_id}", response_model=TagResponse)
def get_tag(tag_id: UUID, db: Session = Depends(get_db)):
    return service.get_tag_by_id(db, tag_id)


@router.post("/", response_model=TagResponse, status_code=201)
def create_tag(data: TagCreate, db: Session = Depends(get_db)):
    return service.create_tag(db, data)


@router.delete("/{tag_id}")
def delete_tag(tag_id: UUID, db: Session = Depends(get_db)):
    return service.delete_tag(db, tag_id)
