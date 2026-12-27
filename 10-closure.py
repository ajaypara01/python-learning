# def counter(start=0):
#     count = start

#     def increment(amount=1):
#         nonlocal count
#         count += amount
#         return count

#     return increment


# count = counter()
# print(count())
# print(count())
# print(count(5))

def create_account(intial_balance=0):
    balance = intial_balance

    def deposit(amount):
        nonlocal balance

        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance

        if amount > balance:
            print("Insufficient funds")
            return balance

        balance -= amount
        return balance

    def get_balance():
        return balance


    return get_balance, deposit, withdraw


bank_account = create_account(100)
get_balance, deposit, withdraw = bank_account
deposit(50)
print(get_balance())

