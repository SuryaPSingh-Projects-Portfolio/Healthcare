from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select

from app.core.config import settings
from app.core.database import Base, SessionLocal, engine
from app.modules.applications import models as application_models  # noqa: F401
from app.modules.applications.models import Application
from app.modules.applications.router import router as applications_router
from app.modules.appointments import models as appointment_models  # noqa: F401
from app.modules.appointments.router import router as appointments_router
from app.modules.providers import models as provider_models  # noqa: F401
from app.modules.providers.router import router as providers_router

DEFAULT_APPLICATIONS = [
    {"code": "medic", "name": "Medic Platform", "description": "Healthcare information system"},
    {"code": "demo", "name": "Demo Application", "description": "Sample consumer for testing"},
]

app = FastAPI(title=settings.app_name, version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(applications_router, prefix=settings.api_prefix)
app.include_router(appointments_router, prefix=settings.api_prefix)
app.include_router(providers_router, prefix=settings.api_prefix)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        for item in DEFAULT_APPLICATIONS:
            exists = db.scalar(select(Application).where(Application.code == item["code"]))
            if not exists:
                db.add(Application(**item))
        db.commit()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "appointments-api"}
