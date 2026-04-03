from pydantic import BaseModel, Field, model_validator
from typing import Optional

class FitnessPlanRequest(BaseModel):
    age: int = Field(..., gt=0)
    gender: str

    heightFeet: Optional[int] = Field(None, ge=0, example=5)
    heightInches: Optional[int] = Field(None, ge=0, le=11, example=8)

    weightKg: int = Field(..., gt=0)
    goal: str
    activityLevel: str
    dietType: str

    @model_validator(mode="after")
    def validate_height(self):
        if self.heightFeet is None and self.heightInches is None:
            raise ValueError("Either heightFeet or heightInches must be provided")

        if (self.heightFeet or 0) == 0 and (self.heightInches or 0) == 0:
            raise ValueError("Height cannot be zero")

        return self
