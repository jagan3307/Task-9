from payment import Payment

class PayPalPayment(Payment):
    def pay(self, amount):
        return f"Paid ₹{amount} using PayPal"