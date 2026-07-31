from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from backend.database import Base


class SecurityEvent(Base):
    __tablename__ = "security_events"

    id = Column(Integer, primary_key=True, index=True)

    severity = Column(String)

    event_type = Column(String)

    description = Column(String)

    source = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)