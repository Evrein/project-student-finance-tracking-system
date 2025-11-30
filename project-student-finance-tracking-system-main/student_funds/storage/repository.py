from student_funds.models.transaction import Transaction
from student_funds.storage.database import get_connection
from datetime import datetime

def add_transaction(transaction: Transaction):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO transactions (type, amount, description, created_at)
        VALUES (?, ?, ?, ?)
    """, (transaction.type, transaction.amount, transaction.description, transaction.created_at.isoformat()))
    conn.commit()
    conn.close()

def delete_transaction(transaction_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transactions WHERE id = ?", (transaction_id,))
    conn.commit()
    conn.close()

def list_transactions():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    transactions = [
        Transaction(
            id=row[0],
            amount=row[1],
            type=row[2],
            description=row[3],
            created_at=datetime.strptime(row[4], '%Y-%m-%dT%H:%M:%S.%f')  # convert string to datetime
        )
        for row in rows
    ]
    return transactions
