from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.applications.dependencies import get_application
from app.modules.applications.models import Application
from app.modules.appointments.models import AppointmentStatus
from app.modules.appointments.schemas import AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.modules.appointments.service import AppointmentService

router = APIRouter(prefix="/applications/{app_code}/appointments", tags=["appointments"])


@router.get("", response_model=list[AppointmentRead])
def list_appointments(
    status_filter: AppointmentStatus | None = Query(default=None, alias="status"),
    from_date: datetime | None = Query(default=None),
    to_date: datetime | None = Query(default=None),
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> list[AppointmentRead]:
    return AppointmentService(db, application).list_appointments(
        status=status_filter, from_date=from_date, to_date=to_date
    )


@router.get("/{appointment_id}", response_model=AppointmentRead)
def get_appointment(
    appointment_id: UUID,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> AppointmentRead:
    appointment = AppointmentService(db, application).get_appointment(appointment_id)
    if not appointment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    return appointment


@router.post("", response_model=AppointmentRead, status_code=status.HTTP_201_CREATED)
def create_appointment(
    payload: AppointmentCreate,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> AppointmentRead:
    try:
        return AppointmentService(db, application).create_appointment(payload)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc


@router.patch("/{appointment_id}", response_model=AppointmentRead)
def update_appointment(
    appointment_id: UUID,
    payload: AppointmentUpdate,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> AppointmentRead:
    appointment = AppointmentService(db, application).update_appointment(appointment_id, payload)
    if not appointment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    return appointment


@router.delete("/{appointment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_appointment(
    appointment_id: UUID,
    application: Application = Depends(get_application),
    db: Session = Depends(get_db),
) -> None:
    if not AppointmentService(db, application).delete_appointment(appointment_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
