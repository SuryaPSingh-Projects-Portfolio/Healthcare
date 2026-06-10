from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.applications.models import Application
from app.modules.applications.service import ApplicationService


def get_application(
    app_code: str,
    db: Session = Depends(get_db),
) -> Application:
    application = ApplicationService(db).get_by_code(app_code)
    if not application or not application.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Application '{app_code}' not found",
        )
    return application
