"""FastAPI Task Management API with SQLModel and Neon PostgreSQL."""

import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlmodel import SQLModel

from database import engine
from routers import tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create database tables on startup."""
    await asyncio.to_thread(SQLModel.metadata.create_all, engine)
    yield


app = FastAPI(
    title="Task Management API",
    description="A REST API for managing tasks built with FastAPI and SQLModel",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(tasks.router)


@app.get("/")
def root():
    """Health check endpoint."""
    return {"status": "healthy", "message": "Task Management API is running"}
