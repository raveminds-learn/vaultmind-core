"""
PDF Parser

Extracts text from digitally generated PDFs using pdfplumber.
Scanned or image-based PDFs are not supported in Phase 1.
"""

import pdfplumber

def extract_text(file_path: str) -> str:
    text = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text.strip())
    if not text:
        raise ValueError(
            "No text could be extracted from this PDF. "
            "VaultMind only supports digitally generated PDFs. "
            "Scanned documents are not supported in Phase 1."
        )
    return "\n\n".join(text)

def extract_tables(file_path: str) -> list:
    tables = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_tables = page.extract_tables()
            if page_tables:
                tables.extend(page_tables)
    return tables
