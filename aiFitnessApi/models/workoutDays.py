from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class WorkoutDay(Base):
    __tablename__ = "workout_days"

    id = Column(Integer, primary_key=True)
    workout_plan_id = Column(
        Integer,
        ForeignKey("workoutPlans.id", ondelete="CASCADE"),
        index=True
    )

    day = Column(String)
