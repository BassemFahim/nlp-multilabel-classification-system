from fastapi import APIRouter
from app.schema import TextInput
from src.inference.predictor import Predictor

router = APIRouter()

@router.post("/predict")
def predict(input: TextInput):
    result = predictor.predict(input.text)
    return {"labels": result}