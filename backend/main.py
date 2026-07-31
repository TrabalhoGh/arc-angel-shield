from fastapi.middleware.cors import CORSMiddleware
from services.security.ai_analyst import generate_ai_summary
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from services.security.phishing_detector import analyze_text
from backend.database import engine, get_db
from models.user import Base, User
from schemas.user_schema import UserCreate
from schemas.login_schema import LoginRequest
from models.security_log import SecurityLog
from services.security.dashboard import get_dashboard_data
from services.user_service import create_user
from services.auth import (
    verify_password,
    create_access_token,
    get_current_user
)

app = FastAPI(title="Arc Angel Shield API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cria tabelas automaticamente
Base.metadata.create_all(bind=engine)


# =========================
# HOME
# =========================
@app.get("/")
def home():
    return {"message": "Arc Angel Shield API is running"}


# =========================
# HEALTH CHECK
# =========================
@app.get("/health")
def health():
    return {"status": "ok"}


# =========================
# REGISTER
# =========================
@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    new_user = create_user(
        db=db,
        name=user.name,
        email=user.email,
        password=user.password
    )

    return {
        "message": "User created successfully",
        "user_id": new_user.id,
        "email": new_user.email
    }


# =========================
# LOGIN
# =========================
@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    if not verify_password(
        data.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {
            "sub": user.email,
            "role": user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# =========================
# PROTECTED ROUTE
# =========================
@app.get("/me")
def me(user=Depends(get_current_user)):

    return {
        "message": "Authenticated user",
        "user": user
    }

from services.auth import require_admin

@app.get("/admin/dashboard")
def admin_dashboard(user=Depends(require_admin)):

    return {
        "message": "Welcome Admin",
        "user": user
    }

@app.post("/analyze/phishing")
def phishing_analysis(payload: dict, db: Session = Depends(get_db), user=Depends(get_current_user)):

    text = payload.get("text", "")

    result = analyze_text(text)

    log = SecurityLog(
        user_email=user["email"],
        event_type="phishing",
        input_text=text,
        score=result["score"],
        verdict=result["verdict"]
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return {
        "input": text,
        "analysis": result,
        "saved_log_id": log.id,
        "analyzed_by": user["email"]
    }

@app.get("/logs")
def get_logs(db: Session = Depends(get_db), user=Depends(get_current_user)):

    logs = db.query(SecurityLog).order_by(SecurityLog.id.desc()).all()

    return {
        "total": len(logs),
        "logs": [
            {
                "user": l.user_email,
                "event": l.event_type,
                "score": l.score,
                "verdict": l.verdict,
                "time": l.created_at
            }
            for l in logs
        ]
    }

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db), user=Depends(get_current_user)):

    return get_dashboard_data(db)

@app.get("/ai/summary")
def ai_summary(db: Session = Depends(get_db), user=Depends(get_current_user)):

    return generate_ai_summary(db)