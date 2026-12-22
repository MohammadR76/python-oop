class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def __validate(self, amount):
        return amount > 0

    def deposit(self, amount):
        if self.__validate(amount):
            self.__balance += amount
            return f"deposit {amount} Toman"
        return "Amount invalid"


account = BankAccount(1000)
# access with Method
print(account.get_balance())

# access directly
# print(account.__balance)  # Error: AttributeError

# deposit
print(account.deposit(500))
print(account.get_balance())

# call private method
# account.__validate(100)  # Error!
