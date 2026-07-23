from bank import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self, account_number, name, balance, interest_rate):
        super().__init__(account_number, name, balance)
        self.interest = interest_rate
        self.interest1 = interest_rate

    def apply_interest(self):
        self.interest /= 100                                    # self.interest = self.interest / 100
        self.balance += self.balance * self.interest            # self.balance = self.balance + self.balance * self.interest

    def __str__(self):
        print(f"Savings Account Number {self.acct} - Owner: {self.name}, Current Balance: {self.balance} at a rate of {self.interest1}%")

rates = SavingsAccount(227346, "Jenkins", 500, 2.5)

#In previous file, used input instead of providing static values. Here it creates an error due to lack of input.
 
rates.apply_interest()
rates.__str__()

# Figure out how to apply interest rate increase to current balance (after changes)