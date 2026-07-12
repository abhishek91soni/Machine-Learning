from pydantic import BaseModel

class IrisInput(BaseModel):
    sepalLength : float
    sepalWidth : float
    petalLength : float
    petalWidth : float
    