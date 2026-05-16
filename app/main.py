from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("models/trained_model.pkl")


class InputData(BaseModel):
    number_courses: int
    time_study: float


@app.get("/")
def home():
    return {"message": "API is running"}


@app.post("/predict")
def predict(data: InputData):
    df = pd.DataFrame([data.dict()])
    prediction = model.predict(df)

    return {
        "predicted_marks": float(prediction[0])
    }
