from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Global Economic Risk Engine API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RiskInput(BaseModel):
    oil: float
    usd: float
    interest: float
    inflation: float
    stock: float

def calculate_score(oil: float, usd: float, interest: float, inflation: float, stock: float):
    score = (
        oil * 2 +
        usd * 2 +
        interest * 3 +
        inflation * 3 +
        abs(stock) * 2
    )

    if score < 20:
        status = "Green"
        risk_level = "Low"
        explanation = "Economic pressure is low."
    elif score < 40:
        status = "Yellow"
        risk_level = "Moderate"
        explanation = "Economic pressure is moderate."
    else:
        status = "Red"
        risk_level = "High"
        explanation = "Economic pressure is high."

    return {
        "stress_score": round(score, 2),
        "status": status,
        "risk_level": risk_level,
        "explanation": explanation
    }

@app.get("/")
def home():
    return {"message": "Global Economy System API running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/stress")
def stress(oil: float, usd: float, interest: float, inflation: float, stock: float):
    return calculate_score(oil, usd, interest, inflation, stock)

@app.post("/v1/analyze")
def analyze(data: RiskInput):
    return calculate_score(
        data.oil,
        data.usd,
        data.interest,
        data.inflation,
        data.stock
    )