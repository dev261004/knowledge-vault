import os
import shutil
from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.models.file import File
from app.models.knowledge import Knowledge
from app.services.file_parser import extract_text_from_file
from app.services.text_chunker import chunk_text

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def upload_and_ingest_file(
    db: Session,
    file: UploadFile,
    user_id: int
):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db_file = File(
        filename=file.filename,
        file_path=file_path,
        uploaded_by=user_id
    )
    db.add(db_file)
    db.commit()
    db.refresh(db_file)

    # 🔥 extract full text
    full_text = extract_text_from_file(file_path)

    # 🔥 chunk the text
    chunks = chunk_text(full_text)

    # 🔥 store each chunk
    for chunk in chunks:
        knowledge = Knowledge(
            content=chunk,
            file_id=db_file.id
        )
        db.add(knowledge)

    db.commit()

    return db_file
