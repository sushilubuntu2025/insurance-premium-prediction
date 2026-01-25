from pydantic import BaseModel,Field, computed_field, field_validator
from typing import Literal, Annotated
from config.cites_tier import tier_1_cities, tier_2_cities

# Pydantic model for payload validation

class PredictionPayload(BaseModel):

    age:Annotated[int,Field(...,ge=0,lt=120, description="Age of the user")]
    weight:Annotated[float,Field(...,ge=0, description="Weight of the user")]
    height:Annotated[float,Field(...,ge=0,lt=2.5, description="Height of the user")]
    income_lpa:Annotated[float,Field(...,ge=0, description="Annual income in LPA")]
    smoker:Annotated[bool,Field(...,description="Is the user a smoker?")]
    city:Annotated[str,Field(..., description="The city user lives in")]
    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the user')]

    #field validator for city
    @field_validator('city')
    @classmethod
    def validate_city(cls, v:str)->str:
        # we have removed any leading/trailing spaces and converted to title case
        v = v.strip().title()
        return v

    # computed field for BMI
    @computed_field
    @property
    def bmi(self)->float:
        return self.weight /(self.height**2)
    
    # computed field for smoker status
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"


    # computed field for age group
    @computed_field
    @property
    def age_group(self)->str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"
    
    # computed field for citizeen status
    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3