from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime

from backend.database import Base


class SecurityLog(Base):
    __tablename__ = "security_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_email = Column(String, index=True)

    event_type = Column(String)  # phishing, login, etc

    input_text = Column(Text)

    score = Column(Integer)

    verdict = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)