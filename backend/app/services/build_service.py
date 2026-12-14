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


def update_build_step_progress(
    db: Session,
    build_id: int,
    step_id: int,
    completed: bool
) -> BuildStep | None:

    step = (
        db.query(BuildStep)
        .filter(
            BuildStep.id == step_id,
            BuildStep.build_id == build_id
        )
        .first()
    )

    if step is None:
        return None

    try:
        # Update de bouwstap
        step.completed = completed

        # Haal alle stappen van deze achtbaan op
        build = (
            db.query(Build)
            .filter(Build.id == build_id)
            .first()
        )

        all_steps = (
            db.query(BuildStep)
            .filter(BuildStep.build_id == build_id)
            .all()
        )

        # Bepaal de status van de volledige achtbaan
        if all(step.completed for step in all_steps):
            build.status = "completed"
        elif any(step.completed for step in all_steps):
            build.status = "in_progress"
        else:
            build.status = "draft"

        db.commit()
        db.refresh(step)

        return step

    except Exception:
        db.rollback()
        raise


def get_all_builds(db: Session) -> list[Build]:
    return (
        db.query(Build)
        .order_by(Build.updated_at.desc())
        .all()
    )