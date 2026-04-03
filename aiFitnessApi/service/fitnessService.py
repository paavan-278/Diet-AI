import json
import os
from fastapi.responses import StreamingResponse
from aiFitnessApi.core.groq_client import groq_client
from database import SessionLocal

from aiFitnessApi.models.workoutmodel import WorkoutPlan
from aiFitnessApi.models.workoutExercise import WorkoutExercise
from aiFitnessApi.models.workoutDays import WorkoutDay
from aiFitnessApi.models.dietPlan import DietPlan
from aiFitnessApi.models.dietMeals import DietMeal
from aiFitnessApi.models.dietItem import DietItem

MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def generateFitnessPlanStream(data, currentUser):
    def event_generator():
        db = SessionLocal()
        client = groq_client()

        full_response = ""

        try:

            workout = WorkoutPlan(
                userId=currentUser["id"],
                age=data.age,
                gender=data.gender,
                heightCm=170,
                weightKg=data.weightKg,
                goal=data.goal,
                activityLevel=data.activityLevel,
            )

            diet = DietPlan(
                userId=currentUser["id"],
                age=data.age,
                gender=data.gender,
                goal=data.goal,
                dietType=data.dietType,
            )

            db.add_all([workout, diet])
            db.commit()
            db.refresh(workout)
            db.refresh(diet)

            prompt = f"""
Return ONLY valid JSON.

{data.__dict__}

Generate a complete 7-day workout & diet plan according to the data i gave you above.

JSON FORMAT:
{{
  "workout": {{
    "day1": [], "day2": [], "day3": [],
    "day4": [], "day5": [], "day6": [], "day7": []
  }},
  "diet": {{
    "breakfast": [],
    "lunch": [],
    "dinner": []
  }}
}}
"""

            stream = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                stream=True,
            )

            for chunk in stream:
                delta = chunk.choices[0].delta

                if hasattr(delta, "content") and delta.content:
                    full_response += delta.content
                    yield delta.content

            data_json = json.loads(full_response)

            for day, exercises in data_json["workout"].items():
                day_row = WorkoutDay(workout_plan_id=workout.id, day=day)
                db.add(day_row)
                db.commit()
                db.refresh(day_row)

                for ex in exercises:
                    db.add(WorkoutExercise(workout_day_id=day_row.id, exercise=ex))

            for meal_type in ["breakfast", "lunch", "dinner"]:
                meal = DietMeal(diet_plan_id=diet.id, meal_type=meal_type)
                db.add(meal)
                db.commit()
                db.refresh(meal)

                for item in data_json["diet"].get(meal_type, []):
                    db.add(DietItem(meal_id=meal.id, item_name=item))

            db.commit()

        except Exception as e:
            yield f"\n[ERROR]: {str(e)}"

        finally:
            db.close()

    return StreamingResponse(event_generator(), media_type="text/plain")
