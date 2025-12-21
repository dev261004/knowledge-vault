from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class Knowledge(Base):
    __tablename__ = "knowledge"

    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    file_id = Column(Integer, ForeignKey("files.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
