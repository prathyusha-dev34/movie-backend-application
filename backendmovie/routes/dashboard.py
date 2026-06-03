from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db

from models.user import User
from models.favorite import Favorite
from models.search_history import SearchHistory

router = APIRouter(tags=["Dashboard"])


@router.get("/dashboard")
def dashboard(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {
            "success": False,
            "message": "User not found"
        }

    total_favorites = (
        db.query(Favorite)
        .filter(Favorite.user_id == user_id)
        .count()
    )

    total_searches = (
        db.query(SearchHistory)
        .filter(SearchHistory.user_id == user_id)
        .count()
    )

    recent_searches = (
        db.query(SearchHistory)
        .filter(SearchHistory.user_id == user_id)
        .order_by(SearchHistory.searched_at.desc())
        .limit(3)
        .all()
    )

    return {
        "total_favorites": total_favorites,
        "total_searches": total_searches,
        "recent_searches": [
            item.keyword
            for item in recent_searches
        ]
    }