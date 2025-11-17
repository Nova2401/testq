import enum

from sqlalchemy import Column, DateTime, Enum, Integer, Text, func

from app.database import Base


class IncidentSource(str, enum.Enum):
    operator = "operator"
    monitoring = "monitoring"
    partner = "partner"


class IncidentStatus(str, enum.Enum):
    new = "new"
    in_progress = "in_progress"
    resolved = "resolved"
    cancelled = "cancelled"


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(Text, nullable=False)
    status = Column(Enum(IncidentStatus), default=IncidentStatus.new, nullable=False)
    source = Column(Enum(IncidentSource), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

