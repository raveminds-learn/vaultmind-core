"""
Seed Data Script

Inserts synthetic transactions for local testing.
Do not run against real data.
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "app"))

from memory.sqlite_client import SQLiteClient
import hashlib

SAMPLE_TRANSACTIONS = [
    {"date": "2025-01-05", "description": "Tesco Superstore",        "amount": -87.43,  "category": "Groceries"},
    {"date": "2025-01-08", "description": "Netflix",                  "amount": -15.99,  "category": "Subscriptions"},
    {"date": "2025-01-10", "description": "Salary",                   "amount": 3500.00, "category": "Income"},
    {"date": "2025-01-12", "description": "Amazon",                   "amount": -42.00,  "category": "Shopping"},
    {"date": "2025-01-15", "description": "Costa Coffee",             "amount": -4.80,   "category": "Eating Out"},
    {"date": "2025-01-18", "description": "TfL",                      "amount": -60.00,  "category": "Transport"},
    {"date": "2025-01-22", "description": "Tesco Superstore",         "amount": -93.10,  "category": "Groceries"},
    {"date": "2025-01-28", "description": "Electricity Bill",         "amount": -120.00, "category": "Utilities"},
    {"date": "2025-02-05", "description": "Tesco Superstore",         "amount": -75.20,  "category": "Groceries"},
    {"date": "2025-02-10", "description": "Salary",                   "amount": 3500.00, "category": "Income"},
    {"date": "2025-02-14", "description": "Restaurant - Date Night",  "amount": -95.00,  "category": "Eating Out"},
    {"date": "2025-02-20", "description": "Gym Membership",           "amount": -40.00,  "category": "Health"},
    {"date": "2025-02-25", "description": "Amazon",                   "amount": -210.00, "category": "Shopping"},
]

def seed():
    db = SQLiteClient()
    records = []
    for t in SAMPLE_TRANSACTIONS:
        uid = hashlib.md5(f"{t['date']}{t['description']}{t['amount']}".encode()).hexdigest()
        records.append({**t, "id": uid, "source_file": "seed_data"})
    db.insert_transactions(records)
    print(f"Inserted {len(records)} sample transactions.")

if __name__ == "__main__":
    seed()
