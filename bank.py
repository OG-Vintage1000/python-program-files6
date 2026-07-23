class BankAccount:
    def __init__(self, account_number, name, balance=0):
        self.acct = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.amount = amount
        if self.amount < 0:
            raise ValueError
        else:
            self.balance += self.amount

    def withdraw(self, amount):
        self.amount = amount
        self.balance -= self.amount
        if self.balance < 0:
            raise ValueError

    def __str__(self):
        print(f"Account Number {self.acct} - Owner: {self.name}, Current Balance: {self.balance}")
    # Will attempt to create exceptions inside function later

final = BankAccount(227346, "Jenkins", 500)      # Account number, name on account, current amount in account
final.__str__()

try:
    numX = int(input("Enter amount to deposit: "))
    final.deposit(numX)
    final.__str__()
except ValueError:
    print("Cannot complete transaction. Need a positive value.")

try:
    numY = int(input("Enter amount to withdraw: "))
    final.withdraw(numY)
    final.__str__()
except ValueError:
    print("Cannot complete transaction. Insufficient funds.")

# A very basic execution of the Bank Account lab, will attempt a loop down the road.