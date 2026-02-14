import re

def check_password_strength(password):
    """
    Evaluates password strength based on industry-standard security criteria.
    """

    score = 0

    # Password length evaluation
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # Uppercase character check
    if re.search(r"[A-Z]", password):
        score += 1

    # Lowercase character check
    if re.search(r"[a-z]", password):
        score += 1

    # Numeric character check
    if re.search(r"[0-9]", password):
        score += 1

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Strength classification
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Moderate"
    else:
        return "Strong"


def main():
    print("\nPassword Strength Checker")
    print("-" * 30)

    password = input("Enter your password: ")
    strength = check_password_strength(password)

    print(f"Password Strength: {strength}")


if __name__ == "__main__":
    main()
