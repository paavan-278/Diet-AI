from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class WorkoutPlan(Base):
    __tablename__ = "workoutPlans"

    id = Column(Integer, primary_key=True, index=True)
    userId = Column(Integer, ForeignKey("users.id"), index=True)

    age = Column(Integer)
    gender = Column(String)
    heightCm = Column(Integer)
    weightKg = Column(Integer)
    goal = Column(String)
    activityLevel = Column(String)
