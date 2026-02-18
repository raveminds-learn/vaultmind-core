"""
Database Initialisation Script

Run once on first startup to ensure all tables and directories exist.
Called automatically by the Docker entrypoint.
"""

import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "app"))

from memory.sqlite_client import SQLiteClient
from memory.lancedb_client import LanceDBClient

def init():
    os.makedirs("/app/data/sqlite",  exist_ok=True)
    os.makedirs("/app/data/lancedb", exist_ok=True)
    os.makedirs("/app/data/uploads", exist_ok=True)

    SQLiteClient()
    LanceDBClient(table_name="budget")

    print("Database initialisation complete.")

if __name__ == "__main__":
    init()
