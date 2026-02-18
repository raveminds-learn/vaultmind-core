"""
Upload Handler Component

Handles CSV and digital PDF uploads, triggers ingestion pipeline,
and embeds transactions into LanceDB.
"""

import os
import streamlit as st
from ingestion.csv_parser import parse_csv
from ingestion.pdf_parser import extract_text
from memory.sqlite_client import SQLiteClient
from memory.lancedb_client import LanceDBClient
from memory.embeddings import get_embedding
import uuid

UPLOAD_PATH = os.getenv("UPLOAD_PATH", "/app/data/uploads")
db     = SQLiteClient()
vector = LanceDBClient(table_name="budget")

def render_upload():
    st.subheader("Upload Financial Documents")
    st.caption("Supported: CSV bank statements, digital PDF payslips and tax documents.")

    uploaded = st.file_uploader(
        "Choose a file",
        type=["csv", "pdf"],
        accept_multiple_files=False
    )

    if uploaded and st.button("Process File"):
        save_path = os.path.join(UPLOAD_PATH, uploaded.name)
        with open(save_path, "wb") as f:
            f.write(uploaded.getbuffer())

        with st.spinner("Processing..."):
            if uploaded.name.endswith(".csv"):
                _process_csv(save_path, uploaded.name)
            elif uploaded.name.endswith(".pdf"):
                _process_pdf(save_path, uploaded.name)

        st.success(f"{uploaded.name} processed and added to your financial history.")

def _process_csv(path: str, filename: str):
    records = parse_csv(path, source_file=filename)
    db.insert_transactions(records)
    vector_records = []
    for r in records:
        text      = f"{r['date']} {r['description']} {r['amount']} {r['category']}"
        embedding = get_embedding(text)
        vector_records.append({
            "id":     r["id"],
            "text":   text,
            "source": filename,
            "vector": embedding,
        })
    vector.insert(vector_records)

def _process_pdf(path: str, filename: str):
    text      = extract_text(path)
    embedding = get_embedding(text[:2000])
    vector.insert([{
        "id":     str(uuid.uuid4()),
        "text":   text[:2000],
        "source": filename,
        "vector": embedding,
    }])
