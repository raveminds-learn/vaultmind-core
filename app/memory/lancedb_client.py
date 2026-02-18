"""
LanceDB Client

Manages vector tables for each agent.
Each agent has its own table for isolated semantic search.
"""

import os
import lancedb
import pyarrow as pa

LANCEDB_PATH = os.getenv("LANCEDB_PATH", "/app/data/lancedb")

SCHEMA = pa.schema([
    pa.field("id",        pa.string()),
    pa.field("text",      pa.string()),
    pa.field("source",    pa.string()),
    pa.field("vector",    pa.list_(pa.float32(), 768)),
])

class LanceDBClient:

    def __init__(self, table_name: str):
        self.db    = lancedb.connect(LANCEDB_PATH)
        self.table = self._get_or_create_table(table_name)

    def _get_or_create_table(self, name: str):
        if name in self.db.table_names():
            return self.db.open_table(name)
        return self.db.create_table(name, schema=SCHEMA)

    def insert(self, records: list[dict]):
        self.table.add(records)

    def search(self, vector: list[float], limit: int = 5) -> list[dict]:
        results = self.table.search(vector).limit(limit).to_list()
        return results
