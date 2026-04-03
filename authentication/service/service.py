import re
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session

from authentication.model.model import User
from authentication.utility.password import hashPassword, verifyPassword
from authentication.utility.otp import generate_otp, otp_expiry_time
from authentication.utility.mail import send_otp_email
from authentication.utility.jwt import create_token

def signup_service(user, db: Session):
    username = user.username.lower()
    email = user.email.lower()

    if db.query(User).filter(User.username == username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    user = User(
        username=username,
        email=email,
        password=hashPassword(user.password),
        is_verified=False,
    )

    token = create_token(user.id, user.username)

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "status": True,
        "message": "Signup successful",
        "accessToken": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
        },
    }


def signin_service(request, db: Session):
    user = db.query(User).filter(User.username == request.username.lower()).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verifyPassword(request.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(user.id, user.username)

    return {
        "status": True,
        "message": "Signin successful",
        "accessToken": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
        },
    }


def send_otp_service(request, db: Session):
    user = db.query(User).filter(User.email == request.email.lower()).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    otp = generate_otp()
    user.otp = otp
    user.otp_expire_at = otp_expiry_time()

    db.commit()

    send_otp_email(user.email, otp)

    return {"status": True, "message": "OTP sent successfully"}


def verify_otp_service(request, db: Session):
    user = (
        db.query(User)
        .filter(User.email == request.email.lower(), User.otp == request.otp)
        .first()
    )

    if not user:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    if user.otp_expire_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="OTP expired")

    user.otp = None
    user.otp_expire_at = None
    user.is_verified = True

    db.commit()

    token = create_token(user.id, user.username)

    return {
        "status": True,
        "message": "OTP verified successfully",
        "accessToken": token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
        },
    }


def reset_password_service(request, db: Session, currentUser: dict):
    user = db.query(User).filter(User.username == currentUser["username"]).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    password = request.newPassword

    if not password:
        raise HTTPException(status_code=400, detail="Password cannot be empty")

    if len(password) < 6:
        raise HTTPException(
            status_code=400, detail="Password must be at least 6 characters long"
        )

    pattern = r"^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]+$"
    if not re.match(pattern, password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one letter, one digit, and one special character",
        )

    user.password = hashPassword(password)
    db.commit()

    return {
        "status": True,
        "message": "Password reset successful",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
        },
    }
