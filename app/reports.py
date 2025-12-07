from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Annotated

from app.database import SessionLocal
from app import models, schemas
from app.auth import get_current_user


router = APIRouter(prefix="/reports", tags=["reports"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.ReportOut, status_code=201)
def create_report(
    report_in: schemas.ReportCreate,
    current_user: Annotated[models.User, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    report = models.Report(
        category=report_in.category,
        message=report_in.message,
        user_id=current_user.id,
    )

    db.add(report)
    db.commit()
    db.refresh(report)

    return report


@router.get("/", response_model=list[schemas.ReportOut])
def list_reports(
    current_user: Annotated[models.User, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    if current_user.role == "staff":
        return db.query(models.Report).filter(
            models.Report.user_id == current_user.id
        ).all()

    return db.query(models.Report).all()
