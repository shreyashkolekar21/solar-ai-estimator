from fastapi import FastAPI
from pydantic import BaseModel
from app.calculator import calculate_solar
from app.proposal import generate_proposal

app = FastAPI()   # ✅ THIS LINE MUST EXIST

class InputData(BaseModel):
    monthly_bill: float

@app.get("/")
def home():
    return {"message": "Solar API Running"}

@app.post("/estimate")
def estimate(data: InputData):
    result = calculate_solar(data.monthly_bill)
    proposal = generate_proposal(result)

    return {
        "calculation": result,
        "proposal": proposal
    }