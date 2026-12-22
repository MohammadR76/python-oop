class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def get_balance(self):
        return self._balance


account = BankAccount(1000)
print(account._balance)
