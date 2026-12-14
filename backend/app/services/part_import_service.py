
import csv
import math
from pathlib import Path

from sqlalchemy.exc import SQLAlchemyError

from app.core.database import SessionLocal
from app.models import Part


PROJECT_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_CSV_PATH = PROJECT_ROOT / "data" / "test_parts.csv"

REQUIRED_COLUMNS = {
    "name",
    "width_mm",
    "height_mm",
    "depth_mm",
    "quantity",
    "category",
}


class CSVImportError(Exception):
    """Raised when the CSV file contains invalid data."""


def read_and_validate_csv(csv_path: Path) -> list[dict]:
    """
    Reads the CSV file and validates all rows before importing.
    """

    if not csv_path.exists():
        raise CSVImportError(
            f"CSV file not found: {csv_path}"
        )

    parts = []
    errors = []
    used_names = set()

    with csv_path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise CSVImportError("CSV file is empty.")

        missing_columns = REQUIRED_COLUMNS - set(reader.fieldnames)

        if missing_columns:
            raise CSVImportError(
                "Missing CSV columns: "
                + ", ".join(sorted(missing_columns))
            )

        for row_number, row in enumerate(reader, start=2):
            try:
                name = (row.get("name") or "").strip()
                category = (row.get("category") or "").strip()
                notes = (row.get("notes") or "").strip() or None
                image_path = (row.get("image_path") or "").strip() or None

                if not name:
                    raise ValueError("Name is required.")

                if not category:
                    raise ValueError("Category is required.")

                if name in used_names:
                    raise ValueError(
                        f"Duplicate name in CSV: {name}"
                    )

                width = float(row["width_mm"])
                height = float(row["height_mm"])
                depth = float(row["depth_mm"])
                quantity = int(row["quantity"])

                dimensions = [width, height, depth]

                if not all(math.isfinite(value) for value in dimensions):
                    raise ValueError("Dimensions must be valid numbers.")

                if any(value <= 0 for value in dimensions):
                    raise ValueError("Dimensions must be greater than zero.")

                if quantity < 0:
                    raise ValueError("Quantity cannot be negative.")

                parts.append({
                    "name": name,
                    "width_mm": width,
                    "height_mm": height,
                    "depth_mm": depth,
                    "quantity": quantity,
                    "category": category,
                    "notes": notes,
                    "image_path": image_path,
                })

                used_names.add(name)

            except (ValueError, TypeError, KeyError) as error:
                errors.append(
                    f"Row {row_number}: {error}"
                )

    if errors:
        raise CSVImportError(
            "CSV validation failed:\n- " + "\n- ".join(errors)
        )

    if not parts:
        raise CSVImportError("No parts found in the CSV file.")

    return parts


def import_parts_from_csv(csv_path: Path = DEFAULT_CSV_PATH) -> dict:
    """
    Imports parts from CSV into SQLite.

    Existing parts are updated based on their name.
    New parts are inserted.
    """

    parts_data = read_and_validate_csv(csv_path)

    inserted = 0
    updated = 0

    try:
        with SessionLocal() as db:
            for part_data in parts_data:
                existing_part = (
                    db.query(Part)
                    .filter(Part.name == part_data["name"])
                    .first()
                )

                if existing_part:
                    for field, value in part_data.items():
                        setattr(existing_part, field, value)

                    updated += 1

                else:
                    new_part = Part(**part_data)
                    db.add(new_part)
                    inserted += 1

            db.commit()

    except SQLAlchemyError as error:
        raise CSVImportError(
            f"Database import failed: {error}"
        ) from error

    return {
        "total": len(parts_data),
        "inserted": inserted,
        "updated": updated,
    }
