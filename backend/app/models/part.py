
from sqlalchemy import (
    Integer,
    String,
    Float,
    Text,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Part(Base):
    __tablename__ = "parts"

    __table_args__ = (
        CheckConstraint(
            "quantity >= 0",
            name="check_part_quantity"
        ),
        CheckConstraint(
            "width_mm > 0 AND height_mm > 0 AND depth_mm > 0",
            name="check_part_dimensions"
        ),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    width_mm: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    height_mm: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    depth_mm: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0
    )

    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    image_path: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )