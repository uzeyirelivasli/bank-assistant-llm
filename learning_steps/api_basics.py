from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


def calculate_monthly_payment(amount, annual_rate, years):
    monthly_rate = annual_rate / 100 / 12
    months = years * 12
    payment = amount * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    return round(payment, 2)


class LoanRequest(BaseModel):
    amount: float = Field(gt=0)
    annual_rate: float = Field(gt=0)
    years: float = Field(gt=0)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/calculate-payment")
def calculate_payment(request: LoanRequest):
    payment = calculate_monthly_payment(
        request.amount, request.annual_rate, request.years
    )
    return {"monthly_payment": payment}