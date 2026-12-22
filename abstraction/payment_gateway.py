from abc import ABC, abstractmethod
from datetime import datetime


class PaymentGateway(ABC):

    def __init__(self, merchant_id):
        self.merchant_id = merchant_id
        self.transactions = []

    @abstractmethod
    def connect(self):
        """Connect to Gateway"""
        pass

    def requests_payment(self, amount, description):
        """Payment Requests"""
        pass

    @abstractmethod
    def verify_payment(self, authority):
        """Verify Payment"""
        pass

    def log_transaction(self, transaction_id, amount, status):
        """Transaction Log"""
        self.transactions.append({
            "id": transaction_id,
            "amount": amount,
            "status": status,
            "date": datetime.now()
        })


class ZarinpalGateway(PaymentGateway):
    def connect(self):
        return "Connect to Zarinpal"

    def requests_payment(self, amount, description):
        authority = f"ZP - {self.merchant_id} - {amount}"
        self.log_transaction(authority, amount, "requested")
        return f"payment link:{authority}"

    def verify_payment(self, authority):
        self.log_transaction(authority, 0, "verified")
        return "Payment verified"


class SamanGateway(PaymentGateway):
    def connect(self):
        return "Connect to Saman Bank"

    def requests_payment(self, amount, description):
        token = f"SM - {self.merchant_id} - {amount}"
        self.log_transaction(token, amount, "requested")
        return f"payment link: {token}"

    def verify_payment(self, authority):
        self.log_transaction(authority, 0, "verified")
        return f"Payment Verified"


def process_payment(gateway: PaymentGateway, amount, description):
    print(gateway.connect())
    link = gateway.requests_payment(amount, description)
    print(link)
    print(f"Transaction: {len(gateway.transactions)}")


# __________________________________________________________________

zarinpal = ZarinpalGateway("MERCHANT-123")
process_payment(zarinpal, 5000, "Buy Product")

saman = SamanGateway("MERCHANT-456")
process_payment(saman, 10000, "Order Payment")