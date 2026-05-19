from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID

from app.modules.categories.schema import CategoryResponse
from app.modules.tags.schema import TagResponse


class NewsCreate(BaseModel):
    title: str
    content: str
    category_id: UUID
    tag_ids: List[UUID] = []

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "FastAPI is awesome",
                "content": "FastAPI is a modern, fast web framework for building APIs with Python.",
                "category_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                "tag_ids": ["b2c3d4e5-f6a7-8901-bcde-f12345678901"]
            }
        }
    }


class NewsUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[UUID] = None
    tag_ids: Optional[List[UUID]] = None

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Updated title",
                "content": "Updated content here.",
                "category_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
                "tag_ids": ["b2c3d4e5-f6a7-8901-bcde-f12345678901"]
            }
        }
    }


class NewsResponse(BaseModel):
    id: UUID
    title: str
    content: str
    created_at: datetime
    category: CategoryResponse
    tags: List[TagResponse] = []

    model_config = {"from_attributes": True}
