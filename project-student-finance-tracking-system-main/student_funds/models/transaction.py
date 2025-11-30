from dataclasses import dataclass
from datetime import datetime

@dataclass
class Transaction:
    id: int
    type: str          # "income" or "expense"
    amount: float
    description: str
    created_at: datetime
