from pydantic import BaseModel, EmailStr

class Signup(BaseModel):
    username:str
    email:EmailStr
    password:str

class login(BaseModel):
    username: str
    password: str

class SendOtp(BaseModel):
    email: EmailStr

class VerifyOtp(BaseModel):
    email: EmailStr
    otp: str

class ResetPassword(BaseModel):
    newPassword: str
