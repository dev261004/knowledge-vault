from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.knowledge import Knowledge

def search_knowledge(
    db: Session,
    query: str,
    skip: int = 0,
    limit: int = 10
):
    return (
        db.query(Knowledge)
        .filter(Knowledge.content.ilike(f"%{query}%"))
        .offset(skip)
        .limit(limit)
        .all()
    )
