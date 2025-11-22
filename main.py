from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()

class CalculationRequest(BaseModel):
    x: float
    y: float

@app.get("/")
def read_root():
    return FileResponse('index.html')

@app.post("/add")
def add(calc: CalculationRequest):
    return {"result": calc.x + calc.y}

@app.post("/subtract")
def subtract(calc: CalculationRequest):
    return {"result": calc.x - calc.y}

@app.post("/multiply")
def multiply(calc: CalculationRequest):
    return {"result": calc.x * calc.y}

@app.post("/divide")
def divide(calc: CalculationRequest):
    if calc.y == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"result": calc.x / calc.y}
