# CODSOFT TASK 3 - PASSWORD GENERATOR

import secrets
import string

print("===== PASSWORD GENERATOR =====")

# Select password complexity
print("\nChoose Password Complexity:")
print("1. Easy (Letters Only)")
print("2. Medium (Letters + Numbers)")
print("3. Strong (Letters + Numbers + Symbols)")

choice = input("\nEnter your choice (1-3): ")

if choice == "1":
    characters = string.ascii_letters

elif choice == "2":
    characters = string.ascii_letters + string.digits

elif choice == "3":
    characters = string.ascii_letters + string.digits + string.punctuation

else:
    print("Invalid choice! Please select between 1 and 3.")
    exit()

# Get password length
while True:
    try:
        length = int(input("\nEnter password length: "))

        if length < 1:
            print("Password length must be at least 1.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter a whole number.")

# Generate password
password = ""

for i in range(length):
    password += secrets.choice(characters)

# Display password
print("\nGenerated Password:", password)
print("Password Length:", len(password))