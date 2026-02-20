import re

def check_password_strength(password):
    has_upper = re.search(r"[A-Z]", password)
    has_lower = re.search(r"[a-z]", password)
    has_digit = re.search(r"\d", password)
    has_symbol = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    missing = []

    if not has_upper:
        missing.append("uppercase letter")
    if not has_lower:
        missing.append("lowercase letter")
    if not has_digit:
        missing.append("number")
    if not has_symbol:
        missing.append("symbol")

    if all([has_upper, has_lower, has_digit, has_symbol]):
        if len(password) >= 12:
            strength = "Strong"
        else:
            strength = "Medium"
    else:
        strength = "Weak"

    return strength, missing

password = input("Enter your password: ")

strength, missing_conditions = check_password_strength(password)

print(f"\nPassword Strength: {strength}")
if missing_conditions:
    print("Missing conditions:", ", ".join(missing_conditions))