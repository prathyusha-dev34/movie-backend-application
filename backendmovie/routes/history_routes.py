from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import SearchHistory, User
from auth import verify_token

router = APIRouter()


def get_user(token: str, db: Session):
    payload = verify_token(token)
    if not payload:
        return None

    return db.query(User).filter(User.id == payload["user_id"]).first()


@router.get("/history")
def get_history(token: str, db: Session = Depends(get_db)):
    user = get_user(token, db)

    return db.query(SearchHistory)\
        .filter(SearchHistory.user_id == user.id)\
        .order_by(SearchHistory.timestamp.desc())\
        .all()