from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.roles import require_roles
from app.models.user import User
from app.api.admin.schemas import UserResponse, RoleUpdateRequest
from app.api.admin import service

router = APIRouter()

@router.get("/users", response_model=list[UserResponse])
def get_users(
    db: Session = Depends(get_db),
    admin: User = Depends(require_roles("admin"))
):
    return service.list_users(db)

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_roles("admin"))
):
    return service.get_user(db, user_id)

@router.put("/users/{user_id}/role", response_model=UserResponse)
def change_user_role(
    user_id: int,
    payload: RoleUpdateRequest,
    db: Session = Depends(get_db),
    admin: User = Depends(require_roles("admin"))
):
    return service.update_user_role(db, user_id, payload.role, admin.id)

@router.put("/users/{user_id}/deactivate")
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_roles("admin"))
):
    service.deactivate_user(db, user_id)
    return {"message": "User deactivated"}

@router.put("/users/{user_id}/activate")
def activate_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_roles("admin"))
):
    service.activate_user(db, user_id)
    return {"message": "User activated"}
