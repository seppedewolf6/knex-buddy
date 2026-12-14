from pydantic import BaseModel, ConfigDict


class PartResponse(BaseModel):
    id: int
    name: str
    width_mm: float
    height_mm: float
    depth_mm: float
    quantity: int
    category: str
    notes: str | None = None
    image_path: str | None = None

    model_config = ConfigDict(from_attributes=True)


class CategorySummary(BaseModel):
    category: str
    part_types: int
    total_quantity: int


class PartSummary(BaseModel):
    total_part_types: int
    total_quantity: int
    categories: list[CategorySummary]
