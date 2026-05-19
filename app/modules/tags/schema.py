from pydantic import BaseModel
from uuid import UUID


class TagCreate(BaseModel):
    name: str

    model_config = {
        "json_schema_extra": {
            "example": {"name": "AI"}
        }
    }


class TagResponse(BaseModel):
    id: UUID
    name: str

    model_config = {"from_attributes": True}
