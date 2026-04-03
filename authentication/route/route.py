from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import SessionLocal
from authentication.schema.schema import (
    Signup,
    login,
    SendOtp,
    VerifyOtp,
    ResetPassword
)
from authentication.service.service import (
    signup_service,
    signin_service,
    send_otp_service,
    verify_otp_service,
    reset_password_service,
)
from authentication.utility.dependencies import getCurrentUser

router = APIRouter(prefix="/auth", tags=["Authentication"])

def getDb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/signup")
def signup(user: Signup, db: Session = Depends(getDb)):
    return signup_service(user, db)

@router.post("/signin")
def signin(request: login, db: Session = Depends(getDb)):
    return signin_service(request, db)

@router.post("/send-otp")
def send_otp(request: SendOtp, db: Session = Depends(getDb)):
    return send_otp_service(request, db)

@router.post("/verify-otp")
def verify_otp(request: VerifyOtp, db: Session = Depends(getDb)):
    return verify_otp_service(request, db)

@router.post("/reset-password")
def reset_password(
    request: ResetPassword,
    db: Session = Depends(getDb),
    currentUser: dict = Depends(getCurrentUser),
):
    return reset_password_service(request, db, currentUser)
