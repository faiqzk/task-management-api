# Task Management API

A REST API for managing tasks built with FastAPI, SQLModel, and Neon PostgreSQL.

## Skills Used

This project was built using the following Claude Code skills:

### Technical Skills

| Skill | Purpose | Files Affected |
|-------|---------|----------------|
| **fastapi-builder** | FastAPI project structure, router organization, dependency injection, HTTP status codes, error handling | `main.py`, `routers/tasks.py` |
| **sqlmodel-db** | Database models with SQLModel, session management, CRUD operations, Neon PostgreSQL integration | `models.py`, `database.py` |
| **pytest-creator** | Test fixtures, TestClient integration, parametrized tests, AAA pattern | `tests/conftest.py`, `tests/test_tasks.py` |

### Daily Workflow Skills

| Skill | Purpose | Files Affected |
|-------|---------|----------------|
| **doc-coauthoring** | Collaborative documentation workflow with context gathering, refinement, and reader testing | `README.md` |
| **pubmed** | Biomedical literature research using PubMed MCP — search 36M+ citations, retrieve abstracts, discover related research | Daily research workflow |

## Setup

### Prerequisites

- Python 3.10+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- Neon PostgreSQL account (or local PostgreSQL)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd task-management-api
   ```

2. Create and activate virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate  # Linux/macOS
   # or
   .venv\Scripts\activate     # Windows
   ```

3. Install dependencies:
   ```bash
   uv pip install -e ".[dev]"
   ```

4. Create `.env` file with your database connection:
   ```
   DATABASE_URL=postgresql://user:password@host/database?sslmode=require
   ```

## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

Access the API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

| Endpoint | Method | Status Codes | Description |
|----------|--------|--------------|-------------|
| `/` | GET | 200 | Health check |
| `/tasks` | POST | 201, 422 | Create a new task |
| `/tasks` | GET | 200 | List all tasks |
| `/tasks/{id}` | GET | 200, 404 | Get a task by ID |
| `/tasks/{id}` | PUT | 200, 404, 422 | Update a task |
| `/tasks/{id}` | DELETE | 200, 404 | Delete a task |

### Request/Response Examples

**Create Task:**
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Task description", "status": "pending"}'
```

**Response:**
```json
{
  "id": 1,
  "title": "My Task",
  "description": "Task description",
  "status": "pending",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

**Update Task Status:**
```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

## Running Tests

Run all tests with pytest:

```bash
pytest tests/ -v
```

Run with coverage:

```bash
pytest tests/ -v --cov=. --cov-report=html
```

## Project Structure

```
task-management-api/
├── .env                  # Database connection string (not in git)
├── .gitignore
├── pyproject.toml        # Project dependencies
├── README.md
├── main.py               # FastAPI application with lifespan
├── database.py           # Database engine and session management
├── models.py             # SQLModel Task model and schemas
├── routers/
│   ├── __init__.py
│   └── tasks.py          # CRUD endpoints
└── tests/
    ├── __init__.py
    ├── conftest.py       # Test fixtures (SQLite override)
    └── test_tasks.py     # Comprehensive test suite
```

## Task Model

```python
class Task:
    id: int                    # Primary key
    title: str                 # Required (1-255 chars)
    description: str | None    # Optional
    status: str                # "pending" or "completed"
    created_at: datetime       # Auto-set on creation
    updated_at: datetime       # Auto-updated on changes
```

## License

MIT
