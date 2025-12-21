from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User

def list_users(db: Session):
    return db.query(User).all()

def get_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def update_user_role(db: Session, user_id: int, new_role: str, admin_id: int):
    user = get_user(db, user_id)

    if user.id == admin_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Admin cannot change own role"
        )

    user.role = new_role
    db.commit()
    db.refresh(user)
    return user

def deactivate_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if(user.is_active == False):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User is already deactivated"
        )
    user.is_active = False
    db.commit()
    return user

def activate_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if(user.is_active == True):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User is already activated"
        )
    user.is_active = True
    db.commit()
    return user

# 