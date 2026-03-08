from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from pypdf import PdfReader

from services.pdf_reader import extract_text_from_pdf
from services.text_splitter import split_text
from services.embeddings import create_embeddings
from vector_db.db import store_embeddings

router = APIRouter()

# Create uploads folder automatically
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def uploadPdf(file: UploadFile = File(...)):
    """Handle uploaded PDF: save file, extract text, create embeddings and store them.

    Returns filename, pages, and a short text preview.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")

    contents = await file.read()

    # get safe filename
    filename = Path(file.filename).name

    # save file in uploads folder
    filepath = UPLOAD_DIR / filename

    with open(filepath, "wb") as f:
        f.write(contents)

    # Step 1: extract text
    text = extract_text_from_pdf(filepath)

    # Try to get pages count using PdfReader (pypdf)
    try:
        reader = PdfReader(filepath)
        pages = len(reader.pages)
    except Exception:
        pages = None

    # Step 2: split text
    chunks = split_text(text)

    # Step 3: create embeddings
    embeddings = create_embeddings(chunks)

    # Step 4: store in vector DB
    store_embeddings(chunks, embeddings)

    return {
        "filename": filename,
        "pages": pages,
        "text_preview": text[:500],
        "saved_to": str(filepath)
    }
