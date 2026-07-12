from fastapi import FastAPI
from app.predict import router

app = FastAPI()

@app.get("/")
def home():
    return {"Iris Species Classification"}

app.include_router(router)