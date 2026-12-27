class Bank:
    bank_name = "ABC Bank"
    def __init__(self, account_number, initial_balance=0):
        self.account_number = account_number
        self.__balance = initial_balance

    @staticmethod
    def get_bank_name():

        return f"The bank name is: {Bank.bank_name}"
    
    def describe_account(self):
        return f"Account Number: {self.account_number}, Balance: {self.__balance}"

    @property # Read-only property
    def Balance(self):
        return self.__balance


bank_account = Bank("123456789", 1000)
print(bank_account.Balance)
print(Bank.get_bank_name())