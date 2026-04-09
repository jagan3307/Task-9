from payment import Payment

class UPIPayment(Payment):
    def pay(self, amount):
        return f"Paid ₹{amount} using UPI"