"""
MCP Tool Definitions - Budget Agent

Each function here becomes a tool that Mistral can call
during inference via the MCP protocol.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from memory.sqlite_client import SQLiteClient

db = SQLiteClient()

def get_transactions(month: str = None, category: str = None) -> dict:
    """
    Retrieve transactions from the database.
    Optionally filter by month (YYYY-MM) or category.
    """
    return db.get_transactions(month=month, category=category)

def categorize_spend(month: str = None) -> dict:
    """
    Return total spending grouped by category for a given month.
    Defaults to the current month.
    """
    return db.get_spend_by_category(month=month)

def flag_anomalies(threshold_multiplier: float = 2.0) -> list:
    """
    Return transactions that are unusually large compared to
    the average for their category.
    """
    return db.get_anomalies(threshold_multiplier=threshold_multiplier)

def compare_months(month_a: str, month_b: str) -> dict:
    """
    Compare total spending between two months (YYYY-MM format).
    Returns category-level breakdown and overall delta.
    """
    return db.compare_months(month_a=month_a, month_b=month_b)
