import re

def analyze_password(password):
    score = 0
    recommendations = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        recommendations.append("Use at least 8 characters")

    if len(password) >= 12:
        score += 1
    else:
        recommendations.append("Use 12+ characters for stronger security")

    # Check uppercase
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        recommendations.append("Add uppercase letters (A-Z)")

    # Check lowercase
    if re.search(r'[a-z]', password):
        score += 1
    else:
        recommendations.append("Add lowercase letters (a-z)")

    # Check numbers
    if re.search(r'[0-9]', password):
        score += 1
    else:
        recommendations.append("Add numbers (0-9)")

    # Check special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        recommendations.append("Add special characters (!@#$%^&*)")

    # Strength label
    if score <= 2:
        strength = "Weak 🔴"
    elif score <= 4:
        strength = "Moderate 🟡"
    else:
        strength = "Strong 🟢"

    print(f"\nPassword: {password}")
    print(f"Strength: {strength} ({score}/6)")
    
    if recommendations:
        print("\nRecommendations:")
        for r in recommendations:
            print(f"  - {r}")
    else:
        print("Great password! No improvements needed.")

if __name__ == "__main__":
    password = input("Enter a password to analyze: ")
    analyze_password(password)
