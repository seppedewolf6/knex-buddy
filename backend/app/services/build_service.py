from sqlalchemy.orm import Session, selectinload

from app.models import Build, BuildStep
from app.schemas.build import BuildCreate


def create_build(db: Session, build_data: BuildCreate) -> Build:
    build = Build(
        name=build_data.name,
        description=build_data.description,
        status=build_data.status,
        design_data=build_data.design_data,
        steps=[
            BuildStep(
                step_number=step.step_number,
                title=step.title,
                instructions=step.instructions,
                blueprint_data=step.blueprint_data,
            )
            for step in build_data.steps
        ]
    )

    try:
        db.add(build)
        db.commit()
        db.refresh(build)

        return build

    except Exception:
        db.rollback()
        raise


def get_build_by_id(db: Session, build_id: int) -> Build | None:
    return (
        db.query(Build)
        .options(selectinload(Build.steps))
        .filter(Build.id == build_id)
        .first()
    )
