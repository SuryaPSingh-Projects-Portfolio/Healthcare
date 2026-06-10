from datetime import datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.modules.applications.models import Application
from app.modules.appointments.models import Appointment, AppointmentStatus
from app.modules.appointments.schemas import AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.modules.providers.models import Provider


class AppointmentService:
    def __init__(self, db: Session, application: Application):
        self.db = db
        self.application = application

    def list_appointments(
        self,
        *,
        status: AppointmentStatus | None = None,
        from_date: datetime | None = None,
        to_date: datetime | None = None,
    ) -> list[AppointmentRead]:
        query = (
            select(Appointment)
            .options(joinedload(Appointment.provider))
            .where(Appointment.application_id == self.application.id)
        )
        if status:
            query = query.where(Appointment.status == status)
        if from_date:
            query = query.where(Appointment.scheduled_at >= from_date)
        if to_date:
            query = query.where(Appointment.scheduled_at <= to_date)
        query = query.order_by(Appointment.scheduled_at.asc())
        appointments = self.db.scalars(query).unique().all()
        return [self._to_read(item) for item in appointments]

    def get_appointment(self, appointment_id: UUID) -> AppointmentRead | None:
        appointment = self.db.scalar(
            select(Appointment)
            .options(joinedload(Appointment.provider))
            .where(
                Appointment.id == appointment_id,
                Appointment.application_id == self.application.id,
            )
        )
        return self._to_read(appointment) if appointment else None

    def create_appointment(self, payload: AppointmentCreate) -> AppointmentRead:
        provider = self.db.scalar(
            select(Provider).where(
                Provider.id == payload.provider_id,
                Provider.application_id == self.application.id,
            )
        )
        if not provider:
            raise ValueError("Provider not found for this application")

        appointment = Appointment(
            application_id=self.application.id,
            **payload.model_dump(),
        )
        self.db.add(appointment)
        self.db.commit()
        self.db.refresh(appointment)
        appointment = self.db.scalar(
            select(Appointment)
            .options(joinedload(Appointment.provider))
            .where(Appointment.id == appointment.id)
        )
        return self._to_read(appointment)

    def update_appointment(
        self, appointment_id: UUID, payload: AppointmentUpdate
    ) -> AppointmentRead | None:
        appointment = self.db.scalar(
            select(Appointment).where(
                Appointment.id == appointment_id,
                Appointment.application_id == self.application.id,
            )
        )
        if not appointment:
            return None

        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(appointment, field, value)

        self.db.commit()
        self.db.refresh(appointment)
        appointment = self.db.scalar(
            select(Appointment)
            .options(joinedload(Appointment.provider))
            .where(Appointment.id == appointment.id)
        )
        return self._to_read(appointment)

    def delete_appointment(self, appointment_id: UUID) -> bool:
        appointment = self.db.scalar(
            select(Appointment).where(
                Appointment.id == appointment_id,
                Appointment.application_id == self.application.id,
            )
        )
        if not appointment:
            return False
        self.db.delete(appointment)
        self.db.commit()
        return True

    @staticmethod
    def _to_read(appointment: Appointment) -> AppointmentRead:
        data = AppointmentRead.model_validate(appointment)
        data.provider_name = appointment.provider.full_name if appointment.provider else None
        return data
