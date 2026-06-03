from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from models.search_history import SearchHistory

router = APIRouter(tags=["Search History"])


@router.get("/history")
def get_history(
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

    history = (
        db.query(SearchHistory)
        .filter(SearchHistory.user_id == user_id)
        .order_by(SearchHistory.searched_at.desc())
        .limit(10)
        .all()
    )

    return {
        "success": True,
        "data": [
            {
                "keyword": item.keyword,
                "searched_at": item.searched_at
            }
            for item in history
        ]
    }