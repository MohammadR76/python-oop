class Payment:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        raise NotImplementedError("Must Be Run")


class CreditCardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number


class CashPayment(Payment):
    def process(self):
        return f"Cash Payment {self.amount} Toman"


class OnlinePayment(Payment):
    def __init__(self, amount, gateway):
        super().__init__(amount)
        self.gateway = gateway

    def process(self):
        return f"Online Payment from this site{self.gateway} & {self.amount} Toman"

