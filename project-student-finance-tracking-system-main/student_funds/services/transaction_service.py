from datetime import datetime
from student_funds.models.transaction import Transaction
from student_funds.storage.repository import add_transaction, delete_transaction, list_transactions

def create_transaction(type_: str, amount: float, description: str):
    transaction = Transaction(
        id=0,
        type=type_,
        amount=amount,
        description=description,
        created_at=datetime.now()
    )
    add_transaction(transaction)

def remove_transaction(transaction_id: int):
    delete_transaction(transaction_id)

def get_all_transactions():
    return list_transactions()
