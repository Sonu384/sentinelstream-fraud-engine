from fastapi import FastAPI
from app.api.transaction import router as transaction_router

app = FastAPI(
    title="SentinelStream",
    description="FinTech Transaction Validation Engine",
    version="1.0.0"
)

app.include_router(transaction_router)

@app.get("/")
def health_check():
    return {"status": "SentinelStream running"}

