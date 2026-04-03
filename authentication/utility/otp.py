import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

OTP_EXPIRE_MINUTES = int(os.getenv("OTP_EXPIRE_MINUTES", 5))

def generate_otp():
    return str(random.randint(100000, 999999))

def otp_expiry_time():
    return datetime.utcnow() + timedelta(minutes=OTP_EXPIRE_MINUTES)
