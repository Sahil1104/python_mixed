'''


Create a BankAccount class with attributes account_number and balance. Create a SavingsAccount class that inherits from BankAccount and adds an interest_rate. Write methods to:

deposit money

withdraw money

calculate yearly interest

'''

class BankAccount:
    def __init__(self,account_number, balance):
        self.account_number = account_number
        self.balance = balance
class SavingAccount(BankAccount):
    def __init__(self, interest_rate,account_number, balance):
        self.interest_rate = interest_rate
        self.cal_interest = 0
        super().__init__(account_number,balance)
    def deposit(self,deposit):
        self.balance = self.balance + deposit 

    def withdraw(self, withdraw):
        self.balance = self.balance - withdraw
    def interest(self):

        self.cal_interest = (self.balance * self.interest_rate * 2)/100
        
    def details(self):
        print("account number", self.account_number, "balance", self.balance,"interest rate", self.interest_rate,"interest" , self.cal_interest, "withdraw" )

SavingAccount1 = SavingAccount(8,7017725057, 100000)
SavingAccount1.deposit(5000)
SavingAccount1.withdraw(2000)
SavingAccount1.interest()
SavingAccount1.details()
