from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os

from .ingest import extract_pdf_pages
from .sectioner import split_into_sections
from .embeddings import add_sections, search_sections
from .tables import extract_tables

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    path = os.path.join(UPLOAD_DIR, file.filename)

    with open(path, "wb") as f:
        f.write(await file.read())

    pages = extract_pdf_pages(path)
    sections = split_into_sections(pages)

    add_sections(sections)
    extract_tables(path)

    return {
        "message": "PDF processed successfully",
        "sections": len(sections)
    }

@app.get("/search")
def search(q: str):
    results = search_sections(q)
    return {"results": results}
