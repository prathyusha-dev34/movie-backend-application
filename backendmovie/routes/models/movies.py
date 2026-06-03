from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from models.search_history import SearchHistory

router = APIRouter(tags=["Movies"])


@router.get("/movies/search")
def search_movie(
    query: str,
    user_id: int,
    db: Session = Depends(get_db)
):
    if not query.strip():
        return {
            "success": False,
            "message": "Invalid request"
        }

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "success": False,
            "message": "User not found"
        }

    history = SearchHistory(
        user_id=user_id,
        keyword=query
    )

    db.add(history)
    db.commit()

    return {
        "success": True,
        "message": "Search history stored"
    }