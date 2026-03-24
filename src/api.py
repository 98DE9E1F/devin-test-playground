"""FastAPI backend for the calculator."""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from src.calculator import Calculator

app = FastAPI(title="Devin Test Playground API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

calc = Calculator()


class CalculateRequest(BaseModel):
    num1: float
    num2: float
    operator: str


class CalculateResponse(BaseModel):
    result: float
    expression: str


class HistoryResponse(BaseModel):
    history: list[str]


@app.post("/api/calculate", response_model=CalculateResponse)
def calculate(req: CalculateRequest):
    """Perform a calculation using the backend Calculator."""
    operators = {
        "add": (calc.add, "+"),
        "subtract": (calc.subtract, "-"),
        "multiply": (calc.multiply, "*"),
        "divide": (calc.divide, "/"),
    }

    if req.operator not in operators:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid operator: {req.operator}. "
                   f"Must be one of: {', '.join(operators.keys())}"
        )

    func, symbol = operators[req.operator]

    if req.operator == "divide" and req.num2 == 0:
        raise HTTPException(status_code=400, detail="Division by zero")

    result = func(req.num1, req.num2)
    expression = f"{req.num1} {symbol} {req.num2} = {result}"

    return CalculateResponse(result=result, expression=expression)


@app.get("/api/history", response_model=HistoryResponse)
def get_history():
    """Get the calculation history."""
    return HistoryResponse(history=calc.get_history())


@app.delete("/api/history")
def clear_history():
    """Clear the calculation history."""
    calc.clear_history()
    return {"message": "History cleared"}
