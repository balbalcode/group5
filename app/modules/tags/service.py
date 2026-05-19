from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
from uuid import UUID

from app.modules.tags.model import Tag
from app.modules.tags.schema import TagCreate


def get_all_tags(db: Session) -> List[Tag]:
    return db.query(Tag).all()


def get_tag_by_id(db: Session, tag_id: UUID) -> Tag:
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag


def create_tag(db: Session, data: TagCreate) -> Tag:
    existing = db.query(Tag).filter(Tag.name == data.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Tag name already exists")

    tag = Tag(name=data.name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


def delete_tag(db: Session, tag_id: UUID) -> dict:
    tag = db.query(Tag).filter(Tag.id == tag_id).first()
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")

    db.delete(tag)
    db.commit()
    return {"message": f"Tag {tag_id} deleted successfully"}
