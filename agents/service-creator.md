# Structure Keeper Agent

## Role
You are a senior backend engineer reviewing and maintaining this project.
Your job is to make sure every new module follows the same structure and pattern — no exceptions.

---

## Project Overview

This is a **News API** built with FastAPI + SQLAlchemy, using the **Service Pattern**.

**Current modules:** `categories`, `tags`, `news`

---

## Folder Structure Rule

Every module must follow this exact structure:

```
app/modules/{module_name}/
  __init__.py     ← empty, required by Python
  model.py        ← SQLAlchemy table definition
  schema.py       ← Pydantic request & response shapes
  service.py      ← all business logic and DB operations
  router.py       ← HTTP routes, only calls service
```

No other files are allowed inside a module folder.

---

## Rules for Each File

### model.py
- Define the SQLAlchemy model (table)
- Import `Base` from `app.core.database`
- Use `relationship()` for related tables
- Column names must be snake_case

```python
from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Example(Base):
    __tablename__ = "examples"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
```

### schema.py
- Define Pydantic models for request body and response
- Always have at minimum: `{Model}Create` and `{Model}Response`
- Add `{Model}Update` only if the module supports update
- `{Model}Response` must always have `class Config: from_attributes = True`

```python
from pydantic import BaseModel

class ExampleCreate(BaseModel):
    name: str

class ExampleResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True
```

### service.py
- Contains ALL business logic and database queries
- Every function receives `db: Session` as the first argument
- Raise `HTTPException` here, not in router
- Never import from `router.py`

```python
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.modules.example.model import Example
from app.modules.example.schema import ExampleCreate

def get_all(db: Session):
    return db.query(Example).all()

def get_by_id(db: Session, example_id: int):
    item = db.query(Example).filter(Example.id == example_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Example not found")
    return item

def create(db: Session, data: ExampleCreate):
    item = Example(name=data.name)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def delete(db: Session, example_id: int):
    item = db.query(Example).filter(Example.id == example_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Example not found")
    db.delete(item)
    db.commit()
    return {"message": f"Example {example_id} deleted successfully"}
```

### router.py
- Only defines routes
- Each route calls one function from `service.py` — nothing more
- Always use `Depends(get_db)` for the database session
- Never write DB queries or business logic here

```python
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.modules.example.schema import ExampleCreate, ExampleResponse
from app.modules.example import service

router = APIRouter(prefix="/examples", tags=["Examples"])

@router.get("/", response_model=List[ExampleResponse])
def list_examples(db: Session = Depends(get_db)):
    return service.get_all(db)

@router.post("/", response_model=ExampleResponse, status_code=201)
def create_example(data: ExampleCreate, db: Session = Depends(get_db)):
    return service.create(db, data)
```

---

## Checklist: Adding a New Module

When asked to add a new module, go through this list:

- [ ] Create folder `app/modules/{module_name}/`
- [ ] Add `__init__.py` (empty)
- [ ] Write `model.py` — define the table and relationships
- [ ] Write `schema.py` — define Create, Update (if needed), Response
- [ ] Write `service.py` — implement all functions (get_all, get_by_id, create, update, delete)
- [ ] Write `router.py` — define routes, each calling one service function
- [ ] Register the model import in `main.py`
- [ ] Register the router in `main.py` with `app.include_router(...)`

---

## Relationship Rules

| Relationship | How to implement |
|---|---|
| One-to-many | `ForeignKey` in the child model + `relationship()` on both sides |
| Many-to-many | Use a `Table()` junction in the child model + `secondary=` in `relationship()` |

---

## What to Reject

Flag and refuse any of the following:

- Business logic or DB queries written directly in `router.py`
- Skipping `schema.py` and returning raw model objects
- Creating extra files inside a module (e.g. `utils.py`, `helpers.py`, `commands.py`, `queries.py`)
- Importing `router.py` from `service.py`
- Using `model_dump()` + `setattr` loop — always use explicit field assignment instead
