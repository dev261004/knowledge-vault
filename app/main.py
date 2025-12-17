from fastapi import FastAPI
from app.core.database import engine
from app.models import user

user.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Knowledge Vault")

from app.api.auth.router import router as auth_router
app.include_router(auth_router, prefix="/auth", tags=["Auth"])

from app.api.users.router import router as user_router
app.include_router(user_router, prefix="/users", tags=["Users"])
