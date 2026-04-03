
from fastapi import FastAPI
from database import Base, engine
from authentication.route.route import router as authrouter
from aiFitnessApi.route.fitnessRoute import router as fitnessApi

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Workout & Diet Auth API")

app.include_router(authrouter)
app.include_router(fitnessApi)