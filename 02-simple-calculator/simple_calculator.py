# ==========================================
#           SIMPLE CALCULATOR
# ==========================================
# Addition
def add(a, b):
    return a + b

# Subtraction
def subtract(a, b):
    return a - b

# Multiplication
def multiply(a, b):
    return a * b

# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b

# Main Menu
while True:

    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("\nThank you for using Simple Calculator!")
        break

    if choice in [1, 2, 3, 4]:

        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        if choice == 1:
            result = add(a, b)

        elif choice == 2:
            result = subtract(a, b)

        elif choice == 3:
            result = multiply(a, b)

        elif choice == 4:
            result = divide(a, b)

        print("Result:", result)

    else:
        print("Invalid choice!")
