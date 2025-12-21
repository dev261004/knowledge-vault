# from fastapi import Depends
# from app.api.auth import router
# from app.dependencies.roles import require_roles


# @router.get("/knowledge")
# def read_knowledge(
#     user=Depends(require_roles("admin", "editor", "viewer"))
# ):
#     return {"message": "Reading knowledge"}

# @router.post("/knowledge/upload")
# def upload_knowledge(
#     user=Depends(require_roles("admin", "editor"))
# ):
#     return {"message": "Upload allowed"}

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.roles import require_roles
from app.models.user import User
from app.api.knowledge import service
from app.api.knowledge.schemas import KnowledgeResponse

router = APIRouter()

@router.get("/search", response_model=list[KnowledgeResponse])
def search(
    q: str = Query(..., min_length=2),
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user: User = Depends(require_roles("admin", "editor", "viewer"))
):
    results = service.search_knowledge(db, q, skip, limit)

    # return previews only
    return [
        KnowledgeResponse(
            id=k.id,
            content_preview=k.content[:200],
            file_id=k.file_id,
            created_at=k.created_at
        )
        for k in results
    ]
