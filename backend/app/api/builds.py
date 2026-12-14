from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.build import BuildCreate, BuildResponse
from app.services import build_service


router = APIRouter()


@router.post(
    "/",
    response_model=BuildResponse,
    status_code=status.HTTP_201_CREATED
)
def create_build(
    build_data: BuildCreate,
    db: Session = Depends(get_db)
):
    return build_service.create_build(
        db=db,
        build_data=build_data
    )


@router.get(
    "/{build_id}",
    response_model=BuildResponse
)
def get_build(
    build_id: int,
    db: Session = Depends(get_db)
):
    build = build_service.get_build_by_id(
        db=db,
        build_id=build_id
    )

    if build is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Build with ID {build_id} not found"
        )

    return build
