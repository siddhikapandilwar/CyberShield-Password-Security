import secrets
import string

print("====================================")
print("       CYBERSHIELD 🔐")
print("    PASSWORD SECURITY TOOLKIT")
print("====================================")
def check_password():
    password = input("\nEnter a test password: ")


    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add a number.")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    # Display security report
    print("\n========== SECURITY REPORT ==========")

    if score == 5 and len(password) >= 12:
        print("Password strength: STRONG")
    elif score >= 3:
        print("Password strength: MEDIUM")
    else:
        print("Password strength: WEAK")

    print("Security score:", score, "/ 5")

    if suggestions:
        print("\nSuggestions to improve:")
        for suggestion in suggestions:
            print("-", suggestion)

    print("\nThank you for using CyberShield!")

def generate_password():
    
    print("\n===== SMART PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length (12-64): "))

    if length < 12 or length > 64:
        print("Please enter a length between 12 and 64.")

    else:
        uppercase = string.ascii_uppercase
        lowercase = string.ascii_lowercase
        numbers = string.digits
        special = string.punctuation

        password_chars = [
            secrets.choice(uppercase),
            secrets.choice(lowercase),
            secrets.choice(numbers),
            secrets.choice(special)
        ]

        all_chars = uppercase + lowercase + numbers + special

        for i in range(length - 4):
            password_chars.append(secrets.choice(all_chars))

        secrets.SystemRandom().shuffle(password_chars)

        new_password = ''.join(password_chars)

        print("\nGenerated password:", new_password)
        print("Password length:", len(new_password))
        print("Password generated successfully!")

except ValueError:
    print("Please enter a valid whole number.")
def show_message():
    print("CyberShield is protecting your passwords!")

show_message()

def main():
    print("\n===== CYBERSHIELD MENU =====")
    print("1. Check Password Strength")
    print("2. Generate Strong Password")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        check_password()
    elif choice == "2":
        generate_password()
    elif choice == "3":
        print("Thank you for using CyberShield!")
    else:
        print("Invalid choice. Please try again.")


main()
