"""Password Strength Checker — by Shabd Vyas."""
import re, sys

def check(password):
    score = 0
    checks = {
        "8+ characters": len(password) >= 8,
        "uppercase letter": bool(re.search(r"[A-Z]", password)),
        "lowercase letter": bool(re.search(r"[a-z]", password)),
        "number": bool(re.search(r"\d", password)),
        "symbol": bool(re.search(r"[^A-Za-z0-9]", password)),
    }
    for name, ok in checks.items():
        print(("PASS" if ok else "FAIL"), "-", name)
        score += ok
    print("Strength:", ["Very Weak", "Weak", "Fair", "Good", "Strong", "Very Strong"][score])

if __name__ == "__main__":
    check(sys.argv[1] if len(sys.argv) > 1 else input("Enter password: "))
