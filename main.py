import string

def analyze_password(password):

    score = 0
    suggestions = []

    print("\n===== SECURECHECK ANALYZER =====")

    # Length Check
    if len(password) >= 12:
        score += 2
        print("Length: PASS")
    else:
        print("Length: FAIL")
        suggestions.append("Use at least 12 characters")

    # Uppercase Check
    if any(c.isupper() for c in password):
        score += 1
        print("Uppercase: PASS")
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase Check
    if any(c.islower() for c in password):
        score += 1
        print("Lowercase: PASS")
    else:
        suggestions.append("Add lowercase letters")

    # Number Check
    if any(c.isdigit() for c in password):
        score += 1
        print("Numbers: PASS")
    else:
        suggestions.append("Add numbers")

    # Special Character Check
    if any(c in string.punctuation for c in password):
        score += 1
        print("Special Characters: PASS")
    else:
        suggestions.append("Add special characters")

    # Strength Result
    print("\n===== RESULT =====")

    if score >= 6:
        print("Strength: STRONG")
    elif score >= 4:
        print("Strength: MEDIUM")
    else:
        print("Strength: WEAK")

    print("\n===== SUGGESTIONS =====")

    for item in suggestions:
        print("-", item)

    if not suggestions:
        print("Good password!")


print("================================")
print(" SECURECHECK PASSWORD ANALYZER ")
print("================================")

password = input("Enter Password: ")

if password:
    analyze_password(password)
else:
    print("Password cannot be empty!")