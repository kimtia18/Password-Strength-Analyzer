from password_checker import analyze_password
from password_generator import generate_password
from database import *

create_database()

print("=" * 50)
print("PASSWORD STRENGTH ANALYZER")
print("=" * 50)

password = input("Enter Password: ")

print()

score, strength, suggestions = analyze_password(password)

print("Password Strength :", strength)
print("Score             :", score)

print()

if password_exists(password):
    print("⚠ This password has been used before.")
else:
    save_password(password)
    print("✓ Password is new.")

print()

if suggestions:
    print("Suggestions:")
    for s in suggestions:
        print("-", s)
else:
    print("Excellent Password!")

print()

print("=" * 50)

choice = input("Generate Strong Password? (y/n): ")

if choice.lower() == "y":

    print()

    print("Generated Password:")

    print(generate_password())