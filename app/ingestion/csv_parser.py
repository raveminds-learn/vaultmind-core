"""
CSV Parser

Parses bank statement CSV exports into normalised transaction records
ready for SQLite insertion and vector embedding.
"""

import pandas as pd
import hashlib
from datetime import datetime

REQUIRED_COLUMNS = {"date", "description", "amount"}

def parse_csv(file_path: str, source_file: str) -> list[dict]:
    df = pd.read_csv(file_path)
    df.columns = [c.strip().lower() for c in df.columns]

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {missing}")

    df["date"]        = pd.to_datetime(df["date"], dayfirst=True).dt.strftime("%Y-%m-%d")
    df["amount"]      = pd.to_numeric(df["amount"], errors="coerce")
    df["description"] = df["description"].astype(str).str.strip()
    df["category"]    = df.get("category", pd.Series(["Uncategorised"] * len(df)))
    df                = df.dropna(subset=["date", "amount"])

    records = []
    for _, row in df.iterrows():
        unique_str = f"{row['date']}{row['description']}{row['amount']}"
        record_id  = hashlib.md5(unique_str.encode()).hexdigest()
        records.append({
            "id":          record_id,
            "date":        row["date"],
            "description": row["description"],
            "amount":      float(row["amount"]),
            "category":    row.get("category", "Uncategorised"),
            "source_file": source_file,
        })
    return records
