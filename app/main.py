from fastapi import FastAPI
from app.core.database import engine, Base

# Import all models so SQLAlchemy can create the tables
from app.modules.categories.model import Category
from app.modules.tags.model import Tag
from app.modules.news.model import News

from app.modules.categories.router import router as categories_router
from app.modules.tags.router import router as tags_router
from app.modules.news.router import router as news_router

# Create all tables on startup
Base.metadata.create_all(bind=engine)

# Tags with descriptions — shown as sections in Swagger
tags_metadata = [
    {
        "name": "Categories",
        "description": "Manage categories. Each news article belongs to **one** category.",
    },
    {
        "name": "Tags",
        "description": "Manage tags. One news article can have **many** tags.",
    },
    {
        "name": "News",
        "description": "Manage news articles. When creating news, provide a `category_id` and a list of `tag_ids`.",
    },
]

app = FastAPI(
    title="News API",
    description="""
A simple News API built with **FastAPI** and **SQLAlchemy**.

## How to use
1. Create a **category** first
2. Create one or more **tags**
3. Create a **news** article using the category ID and tag IDs

## Service Pattern
Each module has two files:
- `service.py` — all business logic and database operations
- `router.py` — HTTP routes that call the service
    """,
    version="1.0.0",
    openapi_tags=tags_metadata,
    docs_url="/docs",       # Swagger UI
    redoc_url="/redoc",     # ReDoc UI (alternative)
)

app.include_router(categories_router)
app.include_router(tags_router)
app.include_router(news_router)
