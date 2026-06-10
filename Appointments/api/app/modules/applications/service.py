from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.applications.models import Application
from app.modules.applications.schemas import ApplicationCreate, ApplicationRead


class ApplicationService:
    def __init__(self, db: Session):
        self.db = db

    def list_applications(self) -> list[ApplicationRead]:
        apps = self.db.scalars(
            select(Application).where(Application.is_active.is_(True)).order_by(Application.name)
        ).all()
        return [ApplicationRead.model_validate(item) for item in apps]

    def get_by_code(self, code: str) -> Application | None:
        return self.db.scalar(select(Application).where(Application.code == code))

    def create_application(self, payload: ApplicationCreate) -> ApplicationRead:
        application = Application(**payload.model_dump())
        self.db.add(application)
        self.db.commit()
        self.db.refresh(application)
        return ApplicationRead.model_validate(application)

    def get_by_id(self, application_id: UUID) -> Application | None:
        return self.db.get(Application, application_id)
