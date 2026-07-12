from fastapi import APIRouter
from app.schemas import IrisInput
from app.model import model

router = APIRouter()

    
species = {
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
}

@router.post("/predict")
def Predict(data:IrisInput):
    prediction = model.predict([[
        data.sepalLength,
        data.sepalWidth,
        data.petalLength,
        data.petalWidth
    ]])
    return {
        "Prediction":species[prediction[0]]
    }
