from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.applications.models import Application
from app.modules.providers.models import Provider
from app.modules.providers.schemas import ProviderCreate, ProviderRead


class ProviderService:
    def __init__(self, db: Session, application: Application):
        self.db = db
        self.application = application

    def list_providers(self) -> list[ProviderRead]:
        providers = self.db.scalars(
            select(Provider)
            .where(Provider.application_id == self.application.id)
            .order_by(Provider.full_name)
        ).all()
        return [ProviderRead.model_validate(item) for item in providers]

    def create_provider(self, payload: ProviderCreate) -> ProviderRead:
        provider = Provider(application_id=self.application.id, **payload.model_dump())
        self.db.add(provider)
        self.db.commit()
        self.db.refresh(provider)
        return ProviderRead.model_validate(provider)

    def get_provider(self, provider_id: UUID) -> Provider | None:
        return self.db.scalar(
            select(Provider).where(
                Provider.id == provider_id,
                Provider.application_id == self.application.id,
            )
        )
