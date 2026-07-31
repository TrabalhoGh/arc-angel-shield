from backend.database import engine, Base

from models.user import User
from models.security_log import SecurityLog
from models.security_event import SecurityEvent

print("Creating tables...")

Base.metadata.create_all(bind=engine)

print("Done!")