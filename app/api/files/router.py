from fastapi import APIRouter, Depends, UploadFile, File as FastAPIFile
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.roles import require_roles
from app.models.user import User
from app.api.files.schemas import FileUploadResponse
from app.api.files import service

router = APIRouter()

@router.post(
    "/upload",
    response_model=FileUploadResponse
)
def upload_file(
    uploaded_file: UploadFile = FastAPIFile(...),
    db: Session = Depends(get_db),
    user: User = Depends(require_roles("admin", "editor"))
):
    return service.upload_and_ingest_file(
        db,
        uploaded_file,
        user.id
    )
