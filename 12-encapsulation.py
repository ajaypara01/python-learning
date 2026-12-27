class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner  # Private attribute
        self.__balance = balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount << self.__balance:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.__balance

    def get_owner(self):
        return self.owner


back_account = BankAccount("Alice", 1000)
back_account.deposit(500)
back_account.withdraw(200)
print(f"Owner: {back_account.get_owner()}")
print(f"Balance: {back_account.get_balance()}")
back_account.owner = "Bob"  # Attempt to modify private attribute (will not work)
print(f"Owner after attempting to modify: {back_account.get_owner()}")