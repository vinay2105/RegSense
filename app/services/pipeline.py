from sqlalchemy.orm import Session

from app.models import Document
from app.services.parser import extract_text
from app.services.sumarizer import generate_summary
from app.services.chunker import chunk_text
from app.services.embeddings import store_embeddings


def process_document(
    document: Document,
    db: Session,
):
    text = extract_text(document.file_path)

    summary = generate_summary(text)
    


    chunks = chunk_text(text)
    

    store_embeddings(
        document.id,
        chunks,
    )
    


    document.summary = summary

    db.commit()

    