from pydantic import BaseModel

class FileUploadResponse(BaseModel):
    id: int
    filename: str

    class Config:
        from_attributes = True
