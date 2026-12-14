
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.part import PartResponse, PartSummary
from app.services import part_service


router = APIRouter()


@router.get(
    "/summary",
    response_model=PartSummary
)
def get_parts_summary(
    db: Session = Depends(get_db)
):
    return part_service.get_inventory_summary(db)


@router.get(
    "/",
    response_model=list[PartResponse]
)
def get_parts(
    category: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    return part_service.get_all_parts(
        db=db,
        category=category
    )


@router.get(
    "/{part_id}",
    response_model=PartResponse
)
def get_part(
    part_id: int,
    db: Session = Depends(get_db)
):
    part = part_service.get_part_by_id(
        db=db,
        part_id=part_id
    )

    if part is None:
        raise HTTPException(
            status_code=404,
            detail=f"Part with ID {part_id} not found"
        )

    return part
