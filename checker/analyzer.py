import re
from checker.entropy import calculate

def analyze(password: str) -> dict:
    from collections import Counter
    score = 0
    feedback = []

    checks = {
        "Length 12+":        len(password) >= 12,
        "Uppercase":         bool(re.search(r"[A-Z]", password)),
        "Lowercase":         bool(re.search(r"[a-z]", password)),
        "Number":            bool(re.search(r"\d", password)),
        "Special character": bool(re.search(r"[^a-zA-Z0-9]", password)),
    }

    for name, passed in checks.items():
        if passed:
            score += 1
        else:
            feedback.append(f"Add: {name}")

    entropy = calculate(password)

    if entropy < 40:
        strength = "Weak"
    elif entropy < 70:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "score": score,
        "max": 5,
        "entropy": entropy,
        "strength": strength,
        "checks": checks,
        "feedback": feedback
    }