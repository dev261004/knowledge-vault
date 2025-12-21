from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.api.auth.schemas import UserCreate, UserLogin, TokenResponse
from app.api.auth.service import register_user, authenticate_user

router = APIRouter()

@router.post("/register", status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    user = register_user(db, payload.email, payload.password)
    return {"id": user.id, "email": user.email}

@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    token = authenticate_user(db, payload.email, payload.password)
    return {"access_token": token}








