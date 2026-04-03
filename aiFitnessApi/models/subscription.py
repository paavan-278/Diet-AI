from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from database import Base

class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Integer)
    status = Column(String)
    payment_id = Column(String)
    order_id = Column(String)
    expires_at = Column(DateTime)
