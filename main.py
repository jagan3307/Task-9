from credit_card import CreditCardPayment
from upi import UPIPayment
from paypal import PayPalPayment

def process_payment(payment_method, amount):
    print(payment_method.pay(amount))   
payments = [
    CreditCardPayment(),
    UPIPayment(),
    PayPalPayment()
]

for payment in payments:
    process_payment(payment, 1000)