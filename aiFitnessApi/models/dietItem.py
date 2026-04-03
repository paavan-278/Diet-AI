from sqlalchemy import Column, Integer, Text, ForeignKey
from database import Base

class DietItem(Base):
    __tablename__ = "diet_items"

    id = Column(Integer, primary_key=True)
    meal_id = Column(
        Integer,
        ForeignKey("diet_meals.id", ondelete="CASCADE"),
        index=True
    )

    item_name = Column(Text)
