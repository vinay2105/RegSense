import os
import shutil
import uuid

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
    status,
)

from app.routes.auth import get_current_user
from app.models import User
from app.services.pipeline import process_document
from app.database import get_db
from sqlalchemy.orm import Session
from app.models import Document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed."
        )

    os.makedirs("uploads", exist_ok=True)

    unique_filename = f"{uuid.uuid4()}_{file.filename}"

    file_path = os.path.join(
        "uploads",
        unique_filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    await file.close()

    document = Document(
        filename = unique_filename,
        file_path = file_path,
        file_size = os.path.getsize(file_path),
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    process_document(document, db)

    return {
        "message": "Document uploaded successfully.",
        "filename": unique_filename,
        "path": file_path,
    }