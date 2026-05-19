# News API

A simple REST API for managing news articles, built with **FastAPI** and **SQLAlchemy**.

## Features

- CRUD for **Categories**, **Tags**, and **News**
- One news belongs to one category
- One news can have many tags
- PostgreSQL database (NeonDB)
- Auto-generated interactive docs via Swagger

---

## Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) — web framework
- [SQLAlchemy](https://www.sqlalchemy.org/) — database ORM
- [Pydantic](https://docs.pydantic.dev/) — data validation
- [PostgreSQL](https://www.postgresql.org/) — database (hosted on NeonDB)

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repo-url>
cd example-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Mac / Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up environment variables

Create a `.env` file in the root folder:

```
DATABASE_URL=postgresql://your_user:your_password@your_host/your_db?sslmode=require
```

### 6. Run the server

```bash
uvicorn app.main:app --reload
```

The API is now running at `http://localhost:8000`

---

## Swagger Documentation

FastAPI generates interactive API docs automatically.

| URL | Tool | Description |
|---|---|---|
| `http://localhost:8000/docs` | Swagger UI | Try out all endpoints directly in the browser |
| `http://localhost:8000/redoc` | ReDoc | Clean, readable API reference |

### How to use Swagger UI

1. Open `http://localhost:8000/docs` in your browser
2. Click on any endpoint to expand it
3. Click **"Try it out"**
4. Fill in the request body (a pre-filled example is provided)
5. Click **"Execute"**
6. See the response below

### Recommended order when trying the API

Since news requires a category and tags to exist first:

```
1. POST /categories   → create a category, copy the returned id
2. POST /tags         → create one or more tags, copy the returned ids
3. POST /news         → create news using the category_id and tag_ids from above
4. GET  /news         → see the news with full category and tags included
```

---

## API Endpoints

### Categories
| Method | Endpoint | Description |
|---|---|---|
| GET | `/categories` | Get all categories |
| GET | `/categories/{id}` | Get one category |
| POST | `/categories` | Create a category |
| DELETE | `/categories/{id}` | Delete a category |

### Tags
| Method | Endpoint | Description |
|---|---|---|
| GET | `/tags` | Get all tags |
| GET | `/tags/{id}` | Get one tag |
| POST | `/tags` | Create a tag |
| DELETE | `/tags/{id}` | Delete a tag |

### News
| Method | Endpoint | Description |
|---|---|---|
| GET | `/news` | Get all news |
| GET | `/news/{id}` | Get one news |
| POST | `/news` | Create a news |
| PUT | `/news/{id}` | Update a news |
| DELETE | `/news/{id}` | Delete a news |

---

## Project Structure

```
example-api/
├── .env                      # Database URL (never commit this)
├── .gitignore
├── requirements.txt
├── app/
│   ├── main.py               # App entry point, registers all routers
│   ├── core/
│   │   └── database.py       # Database connection and session
│   └── modules/
│       ├── categories/
│       │   ├── model.py      # Database table definition
│       │   ├── schema.py     # Request & response shapes
│       │   ├── service.py    # Business logic & DB operations
│       │   └── router.py     # HTTP routes
│       ├── tags/
│       │   └── ...
│       └── news/
│           └── ...
└── agents/
    ├── structure-keeper.md   # Agent: enforces project structure
    └── database-engineer.md  # Agent: helps write model & service fast
```

---

## How to Add a New Module

**1.** Create `app/modules/{name}/` with these 4 files: `__init__.py`, `model.py`, `schema.py`, `service.py`, `router.py`

**2.** Register in `main.py`:

```python
from app.modules.{name}.model import YourModel
from app.modules.{name}.router import router as your_router

app.include_router(your_router)
```

> See `agents/structure-keeper.md` for detailed rules and `agents/database-engineer.md` for model & service templates.

---

## Pattern Used: Service Pattern

```
Request → router.py → service.py → database → service.py → router.py → Response
```

- `router.py` — handles HTTP only (receive request, return response)
- `service.py` — handles everything else (DB queries, validation, logic)
