from fastapi import FastAPI
from app.core.database import engine
from app.models import user,file,knowledge

user.Base.metadata.create_all(bind=engine)
file.Base.metadata.create_all(bind=engine)
knowledge.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Knowledge Vault")

from app.api.auth.router import router as auth_router
app.include_router(auth_router, prefix="/auth", tags=["Auth"])

from app.api.users.router import router as user_router
app.include_router(user_router, prefix="/users", tags=["Users"])

from app.api.admin.router import router as admin_router
app.include_router(admin_router, prefix="/admin", tags=["Admin"])

from app.api.files.router import router as file_router
app.include_router(file_router,prefix="/files", tags=["Files"])

from app.api.knowledge.router import router as knowledge_router
app.include_router(knowledge_router,prefix="/knowledge", tags=["Knowledge"])


