import re

def analyze_text(text: str):
    score = 0
    reasons = []

    text_lower = text.lower()

    # palavras suspeitas
    keywords = [
        "urgent",
        "immediately",
        "verify",
        "password",
        "login",
        "bank",
        "suspended",
        "click here",
        "confirm",
        "security"
    ]

    for word in keywords:
        if word in text_lower:
            score += 15
            reasons.append(f"Keyword detected: {word}")

    # URLs
    urls = re.findall(r"http[s]?://\S+", text)

    if urls:
        score += 25
        reasons.append("Contains URL")

    # excesso de urgência
    if "!!!" in text:
        score += 10
        reasons.append("Excessive urgency !!!")

    # caps lock
    if text.isupper():
        score += 10
        reasons.append("ALL CAPS detected")

    # limitar score
    if score > 100:
        score = 100

    # decisão final
    if score < 40:
        verdict = "SAFE"
    elif score < 70:
        verdict = "SUSPICIOUS"
    else:
        verdict = "PHISHING"

    return {
        "score": score,
        "verdict": verdict,
        "reasons": reasons
    }