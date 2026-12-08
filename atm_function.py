balance = 5000

def check_balance():
    print("Available Balance:", balance)

def deposit(amount):
    global balance

    if amount > 0:
        balance += amount
        print("Amount Deposited Successfully")
    else:
        print("Invalid Amount")

def withdraw(amount):
    global balance

    if amount > 0 and amount <= balance:
        balance -= amount
        print("Withdrawal Successful")
    else:
        print("Insufficient Balance or Invalid Amount")

while True:

    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        check_balance()

    elif choice == 2:
        amount = int(input("Enter Amount: "))
        deposit(amount)

    elif choice == 3:
        amount = int(input("Enter Amount: "))
        withdraw(amount)

    elif choice == 4:
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
