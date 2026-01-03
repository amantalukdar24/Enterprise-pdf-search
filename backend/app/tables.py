import pdfplumber
from .db import tables_collection

def extract_tables(pdf_path: str):
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            for table in tables:
                tables_collection.insert_one({
                    "page": i + 1,
                    "table": table
                })
