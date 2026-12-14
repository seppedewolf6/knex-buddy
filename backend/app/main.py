
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import health, database, parts, builds
from app.core.database import Base, engine
from app.models import Part, Build, BuildStep


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="K'NEX AI Builder",
    description="Local AI-powered K'NEX roller coaster builder",
    version="0.1.0",
    lifespan=lifespan
)


app.include_router(
    health.router,
    prefix="/api",
    tags=["Health"]
)

app.include_router(
    database.router,
    prefix="/api/database",
    tags=["Database"]
)

app.include_router(
    parts.router,
    prefix="/api/parts",
    tags=["Parts"]
)

app.include_router(
    builds.router,
    prefix="/api/builds",
    tags=["Builds"]
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to K'NEX AI Builder API",
        "version": "0.1.0"
    }
