from sqlalchemy import Column, Integer, Text, ForeignKey
from database import Base

class WorkoutExercise(Base):
    __tablename__ = "workout_exercises"

    id = Column(Integer, primary_key=True)
    workout_day_id = Column(
        Integer,
        ForeignKey("workout_days.id", ondelete="CASCADE"),
        index=True
    )

    exercise = Column(Text)
