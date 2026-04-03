from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from aiFitnessApi.schema.fitnessSchema import FitnessPlanRequest
from aiFitnessApi.service.fitnessService import generateFitnessPlanStream
from authentication.utility.dependencies import getCurrentUser

router = APIRouter(prefix="/fitness", tags=["Fitness AI"])

@router.post("/fitness/generate")
def generate_fitness(
    data: FitnessPlanRequest,
    currentUser=Depends(getCurrentUser),
):
    return generateFitnessPlanStream(data, currentUser)
