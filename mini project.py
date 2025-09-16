import re
def check_password_strength(password):
    length = len(password)
    has_lower = re.search(r"[a-z]", password)
    has_upper = re.search(r"[A-Z]", password)
    has_digit = re.search(r"\d", password)
    has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
    if length >= 8 and has_lower and has_upper and has_digit and has_special:
        return "Strong"
    elif length >= 6 and ((has_lower and has_upper) or (has_lower and has_digit) or (has_upper and has_digit)):
        return "Average"
    else:
        return "Weak"
password = input("Enter your password: ")
strength = check_password_strength(password)
print(f"Password Strength: {strength}")
