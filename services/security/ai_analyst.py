from sqlalchemy.orm import Session
from models.security_log import SecurityLog


def generate_ai_summary(db: Session):

    logs = db.query(SecurityLog).all()

    total = len(logs)

    if total == 0:
        return {
            "summary": "No security events recorded yet.",
            "risk_level": "LOW"
        }

    phishing = len([l for l in logs if l.verdict == "PHISHING"])
    safe = len([l for l in logs if l.verdict == "SAFE"])
    suspicious = len([l for l in logs if l.verdict == "SUSPICIOUS"])

    risk_ratio = (phishing / total) * 100

    # risco geral
    if risk_ratio < 30:
        risk_level = "LOW"
    elif risk_ratio < 60:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    # usuário mais atacado
    user_count = {}

    for l in logs:
        user_count[l.user_email] = user_count.get(l.user_email, 0) + 1

    top_user = max(user_count, key=user_count.get)

    # “IA summary”
    summary = f"""
Security Overview Report:

- Total events: {total}
- Phishing attacks: {phishing}
- Safe events: {safe}
- Suspicious events: {suspicious}

Risk level: {risk_level}

Main affected user: {top_user}

Recommendation:
{"Increase phishing awareness training and tighten email filtering" if risk_level == "HIGH" else "Monitor system normally"}
""".strip()

    return {
        "summary": summary,
        "risk_level": risk_level,
        "risk_ratio": round(risk_ratio, 2),
        "top_user": top_user
    }