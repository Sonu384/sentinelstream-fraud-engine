from sqlalchemy import text
from app.db.session import SessionLocal

def insert_transaction(transaction_id: str, amount: float, status: str):
    db = SessionLocal()
    try:
        db.execute(
            text("""
                INSERT INTO transactions (transaction_id, amount, status)
                VALUES (:transaction_id, :amount, :status)
            """),
            {
                "transaction_id": transaction_id,
                "amount": amount,
                "status": status
            }
        )
        db.commit()
    finally:
        db.close()

