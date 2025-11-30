from collections import defaultdict
from datetime import datetime
from student_funds.services.transaction_service import get_all_transactions

def total_balance():
    transactions = get_all_transactions()
    balance = sum(t.amount if t.type == "income" else -t.amount for t in transactions)
    return balance

def category_report():
    transactions = get_all_transactions()
    report = defaultdict(float)
    for t in transactions:
        amount = t.amount if t.type == "income" else -t.amount
        report[t.category] += amount
    return report

def monthly_report():
    transactions = get_all_transactions()
    report = defaultdict(float)
    for t in transactions:
        key = t.date.strftime("%Y-%m")
        amount = t.amount if t.type == "income" else -t.amount
        report[key] += amount
    return report
