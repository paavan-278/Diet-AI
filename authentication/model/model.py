from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String,)

    is_verified = Column(Boolean, default=False)
    otp = Column(String, nullable=True)
    otp_expire_at = Column(DateTime, nullable=True)