from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.applications.dependencies import get_application
from app.modules.applications.models import Application
from app.modules.providers.schemas import ProviderCreate, ProviderRead
from app.modules.providers.service import ProviderService

router = APIRouter(prefix="/applications/{app_code}/providers", tags=["providers"])


@router.get("", response_model=list[ProviderRead])
def list_providers(
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> list[ProviderRead]:
    return ProviderService(db, application).list_providers()


@router.get("/{provider_id}", response_model=ProviderRead)
def get_provider(
    provider_id: UUID,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> ProviderRead:
    provider = ProviderService(db, application).get_provider(provider_id)
    if not provider:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Provider not found")
    return ProviderRead.model_validate(provider)


@router.post("", response_model=ProviderRead, status_code=status.HTTP_201_CREATED)
def create_provider(
    payload: ProviderCreate,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> ProviderRead:
    return ProviderService(db, application).create_provider(payload)
