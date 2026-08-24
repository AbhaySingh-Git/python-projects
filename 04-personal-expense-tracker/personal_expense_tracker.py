# ==========================================
#       PERSONAL EXPENSE TRACKER
# ==========================================

expenses = []


# 1. Add new expense
def add_expense():
    expense_name = input("Enter the expense name: ")
    amount = float(input("Enter the amount: "))
    category = input("Enter the category: ")

    expense = {
        "expense_name": expense_name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


# 2. Display all expenses
def display_expenses():

    if len(expenses) == 0:
        print("\nNo expense records found.")
        return

    print("\n===== ALL EXPENSES =====")

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense {i}")
        print("Expense Name :", expense["expense_name"])
        print("Amount       :", expense["amount"])
        print("Category     :", expense["category"])


# 3. Calculate total expenses
def calculate_total():

    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    print("\n===== TOTAL EXPENSE =====")
    print("Total Expense :", total)


# 4. Display expenses by category
def category_expenses():

    if len(expenses) == 0:
        print("\nNo expense records found.")
        return

    category = input("Enter category: ")

    total = 0

    print(f"\n===== {category.upper()} EXPENSES =====")

    for expense in expenses:

        if expense["category"].lower() == category.lower():

            print(
                expense["expense_name"],
                "- ₹",
                expense["amount"]
            )

            total = total + expense["amount"]

    print("\nCategory Total :", total)


# 5. Main Menu
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. Display All Expenses")
    print("3. Calculate Total Expenses")
    print("4. View Expenses by Category")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_expense()

    elif choice == 2:
        display_expenses()

    elif choice == 3:
        calculate_total()

    elif choice == 4:
        category_expenses()

    elif choice == 5:
        print("\nThank you for using Personal Expense Tracker!")
        break

    else:
        print("\nInvalid choice!")
