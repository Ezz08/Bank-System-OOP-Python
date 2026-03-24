class Account:

    total_accounts = 0

    def __init__(self,owner_name,account_number,balance):
        self.owner_name = owner_name
        self.account_number = account_number
        self.balance = balance
        Account.total_accounts += 1

    @classmethod
    def get_count(cls):
        return f"Total of accounts = {cls.total_accounts}"    

    def __str__(self):
        return f"Account[{self.account_number}] - Owner[{self.owner_name}] - Balance[{self.balance}]"  

    def __lt__(self,other):
        return self.balance < other.balance   

    def __add__(self,other):
        return f"The sum of two accounts = {self.balance + other.balance} dollar"
    
    def __getitem__(self, key):
        if key == "owner_name":
            return self.owner_name
        elif key == "account_number":
            return self.account_number
        elif key == "balance":
            return self.balance
        else:
            return f"Key {key} was not found"

    def deposit(self,amount):
        self.balance += amount
        print("Deposit successful")

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient balance in Account")
        else:
            self.balance -= amount
            print("Withdraw successful in Account")     

    @property
    def show_balance(self):
        return self.balance   

class SavingsAccount(Account):
    def __init__(self,owner_name,account_number,balance,interest_rate):
        super().__init__(owner_name,account_number,balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest of {interest} added to savings account") 

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient balance in Savings Account")
        else:
            self.balance -= amount
            print("Withdraw successful in Savings Account") 

class Average:
    def __init__(self):
        self.accounts = []

    def add_account(self,account):
        self.accounts.append(account)         

    def average_balance(self):   
        if not self.accounts:
            print("There are no accounts")
            return 0
        total = 0
        for acc in self.accounts:
            total += acc.balance
        avg = total / len(self.accounts)            
        print(f"The Average of accounts = {avg}")
        return avg    
