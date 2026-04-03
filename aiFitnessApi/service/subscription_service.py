from datetime import datetime, timedelta
from aiFitnessApi.models.subscription import Subscription
from aiFitnessApi.core.razorpay_client import razorpay_client

def create_upi_order(amount: int):
    order = razorpay_client.order.create({
        "amount": amount * 100,
        "currency": "INR",
        "payment_capture": 1
    })
    return order