from pydantic import BaseModel
from uuid import UUID


class CategoryCreate(BaseModel):
    name: str

    model_config = {
        "json_schema_extra": {
            "example": {"name": "Technology"}
        }
    }


class CategoryResponse(BaseModel):
    id: UUID
    name: str

    model_config = {"from_attributes": True}
