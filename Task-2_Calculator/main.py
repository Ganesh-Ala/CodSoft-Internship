
# CODSOFT TASK 2 - PYTHON CALCULATOR

def addition(a, b):             #Addition
    return a + b

def subtraction(a, b):          #Subtraction
    return a - b

def multiplication(a, b):       #Multiplication
    return a * b

def division(a, b):             #Division
    if b != 0:
        return a / b
    else:
        return "Error: Cannot divide by zero!"

def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number

        except ValueError:
            print("Invalid input! Please enter a valid number.")

print("===== PYTHON CALCULATOR =====")      #Main Program

while True:

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using Python Calculator!")
        break

    elif choice in ["1", "2", "3", "4"]:

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        if choice == "1":
            result = addition(num1, num2)

        elif choice == "2":
            result = subtraction(num1, num2)

        elif choice == "3":
            result = multiplication(num1, num2)

        elif choice == "4":
            result = division(num1, num2)

        if isinstance(result, (int, float)):
            print("Result:", round(result, 2))
        else:
            print("Result:", result)

    else:
        print("Invalid choice! Please select between 1 and 5.")
