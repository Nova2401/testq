from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Incident, IncidentStatus
from app.schemas import IncidentCreate, IncidentResponse, IncidentStatusUpdate

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.post("", response_model=IncidentResponse, status_code=status.HTTP_201_CREATED)
def create_incident(payload: IncidentCreate, db: Session = Depends(get_db)):
    incident = Incident(
        description=payload.description,
        source=payload.source,
        status=payload.status or IncidentStatus.new,
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return incident


@router.get("", response_model=list[IncidentResponse])
def list_incidents(status: IncidentStatus | None = None, db: Session = Depends(get_db)):
    stmt = select(Incident)
    if status:
        stmt = stmt.where(Incident.status == status)
    incidents = db.execute(stmt).scalars().all()
    return incidents


@router.patch("/{incident_id}/status", response_model=IncidentResponse)
def update_incident_status(
    incident_id: int, payload: IncidentStatusUpdate, db: Session = Depends(get_db)
):
    incident = db.get(Incident, incident_id)
    if not incident:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Не найдено")
    incident.status = payload.status
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return incident

