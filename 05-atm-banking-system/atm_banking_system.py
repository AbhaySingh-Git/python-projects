# ==========================================
#          ATM / BANKING SYSTEM
# ==========================================

balance = 10000
transactions = []


# 1. Check Account Balance
def check_balance():
    return balance


# 2. Deposit Money
def deposit():
    global balance

    amount = float(input("Enter deposit amount: ₹"))

    if amount > 0:
        balance = balance + amount

        transactions.append(f"Deposit: ₹{amount}")

        print("\nDeposit successful!")
        print("New Balance: ₹", balance)

    else:
        print("\nInvalid deposit amount.")


# 3. Withdraw Money
def withdraw():
    global balance

    amount = float(input("Enter withdrawal amount: ₹"))

    if amount <= 0:
        print("\nInvalid withdrawal amount.")

    elif amount > balance:
        print("\nInsufficient Balance!")

    else:
        balance = balance - amount

        transactions.append(f"Withdraw: ₹{amount}")

        print("\nWithdrawal successful!")
        print("New Balance: ₹", balance)


# 4. Transaction History
def transaction_history():

    if len(transactions) == 0:
        print("\nNo transactions found.")
        return

    print("\n===== TRANSACTION HISTORY =====")

    for i, transaction in enumerate(transactions, start=1):
        print(i, ".", transaction)


# 5. Main Menu
while True:

    print("\n================================")
    print("       ATM / BANKING SYSTEM")
    print("================================")

    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:

        result = check_balance()
        print("\nCurrent Balance: ₹", result)

    elif choice == 2:

        deposit()

    elif choice == 3:

        withdraw()

    elif choice == 4:

        transaction_history()

    elif choice == 5:

        print("\nThank you for using ATM / Banking System!")
        break

    else:

        print("\nInvalid choice! Please try again.")
