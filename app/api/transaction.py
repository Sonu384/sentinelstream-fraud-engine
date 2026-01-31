from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from app.services.idempotency import (
    get_idempotent_response,
    store_idempotent_response
)
from app.services.ledger import insert_transaction
import uuid

router = APIRouter()


class TransactionRequest(BaseModel):
    amount: float


@router.post("/transaction")
def process_transaction(
    request: TransactionRequest,
    idempotency_key: str = Header(...)
):
    # 1. Check idempotency
    cached_response = get_idempotent_response(idempotency_key)
    if cached_response:
        return cached_response

    # 2. Basic validation
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="Invalid amount")

    # 3. Generate transaction ID
    transaction_id = str(uuid.uuid4())

    # 4. Insert into ledger (immutable)
    insert_transaction(
        transaction_id=transaction_id,
        amount=request.amount,
        status="APPROVED"
    )

    # 5. Build response
    response = {
        "transaction_id": transaction_id,
        "status": "APPROVED",
        "amount": request.amount
    }

    # 6. Store idempotent response
    store_idempotent_response(idempotency_key, response)

    return response
