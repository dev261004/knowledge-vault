from pydantic import BaseModel
from datetime import datetime

class KnowledgeResponse(BaseModel):
    id: int
    content_preview: str
    file_id: int
    created_at: datetime

    class Config:
        from_attributes = True
