from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.models import IncidentSource, IncidentStatus


class IncidentBase(BaseModel):
    description: str = Field(..., max_length=5_000)
    source: IncidentSource


class IncidentCreate(IncidentBase):
    status: Optional[IncidentStatus] = None


class IncidentResponse(BaseModel):
    id: int
    description: str
    status: IncidentStatus
    source: IncidentSource
    created_at: datetime

    class Config:
        from_attributes = True


class IncidentStatusUpdate(BaseModel):
    status: IncidentStatus

