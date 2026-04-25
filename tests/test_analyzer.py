from checker.analyzer import analyze

def test_weak_password():
    result = analyze("123")
    assert result["strength"] == "Weak"

def test_strong_password():
    result = analyze("StrongPass123!")
    assert result["score"] >= 6