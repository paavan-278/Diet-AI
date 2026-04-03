from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class DietMeal(Base):
    __tablename__ = "diet_meals"

    id = Column(Integer, primary_key=True)
    diet_plan_id = Column(
        Integer,
        ForeignKey("dietPlans.id", ondelete="CASCADE"),
        index=True
    )

    meal_type = Column(String)
