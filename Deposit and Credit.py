class BankAccount:

    def __init__(self,name,acc_no,balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance


    def deposit(self,amount):
        self.balance += amount
        print('RS',amount,'Was debited')
        print('Total Balance =',self.get_bal())



    def credit(self,amount):
        self.balance -= amount
        print('RS',amount,'Was credited')
        print('Total Balance =',self.get_bal())


    def get_bal(self):
        return self.balance

name = input('Enter a Account Holder Name:')
acc_no = int(input('Enter a Account Number:'))
balance = float(input('Enter a Initial Balance:'))
    

obj = BankAccount('Omakr Patil','123456789',1000)

amount = float(input('Enter a Deposit Amount:'))
obj.deposit(amount)

amount = float(input('Enter a Credit Amount:'))
obj.credit(amount)