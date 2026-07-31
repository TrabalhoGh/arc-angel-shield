from sqlalchemy.orm import Session
from models.user import User
from services.auth import hash_password


def create_user(db: Session, name: str, email: str, password: str):
    user = User(
        name=name,
        email=email,
        password_hash=hash_password(password),
        role="analyst",
        is_active=True
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user