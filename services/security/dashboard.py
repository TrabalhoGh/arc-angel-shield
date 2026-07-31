from sqlalchemy.orm import Session
from models.security_log import SecurityLog
from sqlalchemy import func
from datetime import datetime, timedelta


def get_dashboard_data(db: Session):

    total_events = db.query(SecurityLog).count()

    phishing_count = db.query(SecurityLog).filter(
        SecurityLog.verdict == "PHISHING"
    ).count()

    safe_count = db.query(SecurityLog).filter(
        SecurityLog.verdict == "SAFE"
    ).count()

    suspicious_count = db.query(SecurityLog).filter(
        SecurityLog.verdict == "SUSPICIOUS"
    ).count()

    # últimos 7 dias
    seven_days_ago = datetime.utcnow() - timedelta(days=7)

    daily = db.query(
        func.date(SecurityLog.created_at),
        func.count(SecurityLog.id)
    ).filter(
        SecurityLog.created_at >= seven_days_ago
    ).group_by(
        func.date(SecurityLog.created_at)
    ).all()

    # usuários mais atacados
    top_users = db.query(
        SecurityLog.user_email,
        func.count(SecurityLog.id)
    ).group_by(
        SecurityLog.user_email
    ).order_by(
        func.count(SecurityLog.id).desc()
    ).limit(5).all()

    return {
        "total_events": total_events,
        "phishing": phishing_count,
        "safe": safe_count,
        "suspicious": suspicious_count,
        "risk_ratio": round(phishing_count / total_events * 100, 2) if total_events > 0 else 0,
        "daily_events": [
            {"date": str(d[0]), "count": d[1]} for d in daily
        ],
        "top_users": [
            {"user": u[0], "count": u[1]} for u in top_users
        ]
    }