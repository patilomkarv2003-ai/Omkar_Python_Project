class BankAccount:

    def __init__(self, name, acc_no, balance, pin):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance
        self.pin = pin
        self.transactions = []

    def deposit(self):
        amount = float(input("Enter Deposit Amount: ₹"))

        if amount <= 0:
            print("Invalid Amount!")
            return

        self.balance += amount
        self.transactions.append(f"Deposited ₹{amount}")

        print("₹", amount, "Deposited Successfully")
        print("Current Balance: ₹", self.balance)

    def withdraw(self):
        amount = float(input("Enter Withdraw Amount: ₹"))

        if amount <= 0:
            print("Invalid Amount!")
            return

        if amount > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn ₹{amount}")

            print("₹", amount, "Withdrawn Successfully")
            print("Current Balance: ₹", self.balance)

    def check_balance(self):
        print("\n------ ACCOUNT DETAILS ------")
        print("Account Holder :", self.name)
        print("Account Number :", self.acc_no)
        print("Available Balance : ₹", self.balance)

    def transaction_history(self):

        if len(self.transactions) == 0:
            print("No Transactions Found.")
        else:
            print("\n------ TRANSACTION HISTORY ------")
            for i in self.transactions:
                print(i)

    def change_pin(self):

        old = input("Enter Old PIN: ")

        if old == self.pin:
            new = input("Enter New PIN: ")
            self.pin = new
            print("PIN Changed Successfully.")
        else:
            print("Incorrect PIN!")

print("=========== BANK MANAGEMENT SYSTEM ===========")

name = input("Enter Account Holder Name : ")
acc = input("Enter Account Number : ")
balance = float(input("Enter Initial Balance : ₹"))
pin = input("Create 4 Digit PIN : ")

obj = BankAccount(name, acc, balance, pin)

while True:

    print("\n========== MENU ==========")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Transaction History")
    print("5. Change PIN")
    print("6. Exit")

    choice = input("Enter Your Choice : ")

    if choice == "1":
        obj.deposit()

    elif choice == "2":
        obj.withdraw()

    elif choice == "3":
        obj.check_balance()

    elif choice == "4":
        obj.transaction_history()

    elif choice == "5":
        obj.change_pin()

    elif choice == "6":
        print("\nThank You For Using Our Bank.")
        break

    else:
        print("Invalid Choice!")
