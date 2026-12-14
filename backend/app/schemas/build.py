
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BuildStepCreate(BaseModel):
    step_number: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=150)
    instructions: str = Field(min_length=1)
    blueprint_data: dict | None = None


class BuildCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str | None = None
    status: str = "draft"
    design_data: dict | None = None
    steps: list[BuildStepCreate] = Field(default_factory=list)


class BuildStepResponse(BaseModel):
    id: int
    build_id: int
    step_number: int
    title: str
    instructions: str
    blueprint_data: dict | None
    completed: bool

    model_config = ConfigDict(from_attributes=True)


class BuildResponse(BaseModel):
    id: int
    name: str
    description: str | None
    status: str
    design_data: dict | None
    created_at: datetime
    updated_at: datetime
    steps: list[BuildStepResponse]

    model_config = ConfigDict(from_attributes=True)


class BuildStepProgressUpdate(BaseModel):
    completed: bool