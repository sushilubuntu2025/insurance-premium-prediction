from fastapi import FastAPI
from pydantic import BaseModel,Field, computed_field
from typing import Literal, Annotated
from fastapi.responses import JSONResponse
import pickle
import pandas as pd



# Load the pre-trained model

# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)


app = FastAPI()
#The model is loaded during FastAPI startup to avoid reload crashes, and derived features are generated using Pydantic computed fields for clean inference pipelines.
@app.on_event("startup")
def load_model():
    global model
    with open("models/model.pkl", "rb") as f:
        model = pickle.load(f)

tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]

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


@app.post("/predict")
def predict(data: PredictionPayload):

    input_df=pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])

    prediction = model.predict(input_df)[0]
    return JSONResponse(status_code=200, content={'predicted_category': prediction})
