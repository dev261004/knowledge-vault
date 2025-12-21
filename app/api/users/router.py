from app.dependencies.roles import require_roles
from fastapi import APIRouter, Depends
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter()

@router.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }

@router.get("/admin-only")
def admin_dashboard(
    user=Depends(require_roles("admin"))
):
    return {"message": "Welcome admin"}




