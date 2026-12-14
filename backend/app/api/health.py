from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "status": "ok",
        "application": "K'NEX AI Builder",
        "message": "Backend is running"
    }