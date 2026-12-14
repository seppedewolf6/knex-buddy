from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models import Part


def get_all_parts(
    db: Session,
    category: str | None = None
) -> list[Part]:

    query = db.query(Part)

    if category:
        query = query.filter(
            func.lower(Part.category) == category.lower()
        )

    return query.order_by(Part.id).all()


def get_part_by_id(
    db: Session,
    part_id: int
) -> Part | None:

    return db.query(Part).filter(
        Part.id == part_id
    ).first()


def get_inventory_summary(db: Session) -> dict:

    total_part_types = db.query(
        func.count(Part.id)
    ).scalar() or 0

    total_quantity = db.query(
        func.sum(Part.quantity)
    ).scalar() or 0

    category_results = (
        db.query(
            Part.category,
            func.count(Part.id),
            func.sum(Part.quantity)
        )
        .group_by(Part.category)
        .order_by(Part.category)
        .all()
    )

    categories = [
        {
            "category": category,
            "part_types": part_types,
            "total_quantity": quantity or 0
        }
        for category, part_types, quantity in category_results
    ]

    return {
        "total_part_types": total_part_types,
        "total_quantity": total_quantity,
        "categories": categories
    }
