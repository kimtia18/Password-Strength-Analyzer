import re

from common_passwords import COMMON_PASSWORDS


def analyze_password(password):

    score = 0
    suggestions = []

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Increase password length to at least 12 characters.")

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special Characters
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 2
    else:
        suggestions.append("Add special characters.")

    # Common Password
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.append("Do not use common passwords.")

    # Repeated Characters
    if re.search(r"(.)\1\1", password):
        suggestions.append("Avoid repeated characters like aaa or 111.")

    # Strength
    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    elif score <= 6:
        strength = "Strong"

    else:
        strength = "Very Strong"

    return score, strength, suggestions