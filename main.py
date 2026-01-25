from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import PredictionPayload
from schema.prediction_schema import PredictionResponse
from models.predict import predict_output, model, MODEL_VERSION

app = FastAPI()

#The model is loaded during FastAPI startup to avoid reload crashes, and derived features are generated using Pydantic computed fields for clean inference pipelines.
# @app.on_event("startup")
# def load_model():
#     global model
#     with open("models/model.pkl", "rb") as f:
#         model = pickle.load(f)

        
# human readable home endpoint
@app.get("/")
def home():
    return {"message":"Insurance Premium Category Predictor API"}

# machine readable health check endpoint
@app.get("/health")
def health():
    return {"status":"OK","version":MODEL_VERSION,"model_loaded":model is not None,"message":"API is healthy and running"}

@app.post("/predict",response_model=PredictionResponse)
def predict(data: PredictionPayload):

    input_df={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    try:
        prediction = predict_output(input_df)
        return JSONResponse(status_code=200, content={'response': prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={str(e)})