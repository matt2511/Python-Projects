"""
Password Strength Checker
Author: Matthew W.
Description:
Checks password strength based on several factors, such as the length, 
use of uppercase and lowercase letters, numbers, and symbols. Runs 
in a loop until the user exits. 
"""

import string


def check_password_strength(password):
    score = 0
    missing = []

    if len(password) >= 12:
        score += 1
    else:
        missing.append("At least 12 characters")

    if any(c.islower() for c in password):
        score += 1
    else:
        missing.append("A lowercase letter")

    if any(c.isupper() for c in password):
        score += 1
    else:
        missing.append("An uppercase letter")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        missing.append("A number")

    if any(c in string.punctuation for c in password):
        score += 1
    else:
        missing.append("A special symbol (!, @, #, $, etc.)")

    if score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Mediocre"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    result = f"{strength} ({score}/5)"
    if missing:
        result += "\nMissing:\n- " + "\n- ".join(missing)
    return result


while True:
    password = input("Enter a password: (or type exit)")

    if password.lower() == "exit":
        print("Goodbye!")
        break

    strength = check_password_strength(password)
    print(f"Password Strength: {strength}")
