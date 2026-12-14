from fastapi import FastAPI
from app.api import health, database


app = FastAPI(
    title="K'NEX AI Builder",
    description="Local AI-powered K'NEX roller coaster builder",
    version="0.1.0"
)


# Register API routers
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


@app.get("/")
async def root():
    return {
        "message": "Welcome to K'NEX AI Builder API",
        "version": "0.1.0"
    }