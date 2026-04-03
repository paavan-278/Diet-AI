from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class DietPlan(Base):
    __tablename__ = "dietPlans"

    id = Column(Integer, primary_key=True, index=True)
    userId = Column(Integer, ForeignKey("users.id"), index=True)

    age = Column(Integer)
    gender = Column(String)
    goal = Column(String)
    dietType = Column(String)
