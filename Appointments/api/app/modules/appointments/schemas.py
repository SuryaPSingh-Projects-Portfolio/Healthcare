from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.modules.appointments.models import AppointmentStatus


class AppointmentBase(BaseModel):
    attendee_external_id: str = Field(min_length=1, max_length=64)
    attendee_display_name: str = Field(min_length=1, max_length=200)
    provider_id: UUID
    scheduled_at: datetime
    duration_minutes: int = Field(default=30, ge=15, le=240)
    reason: str | None = None
    notes: str | None = None


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentUpdate(BaseModel):
    scheduled_at: datetime | None = None
    duration_minutes: int | None = Field(default=None, ge=15, le=240)
    status: AppointmentStatus | None = None
    reason: str | None = None
    notes: str | None = None


class AppointmentRead(AppointmentBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    application_id: UUID
    status: AppointmentStatus
    created_at: datetime
    updated_at: datetime
    provider_name: str | None = None
