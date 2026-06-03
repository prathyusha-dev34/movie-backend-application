from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.favorite import Favorite
from models.user import User

router = APIRouter(tags=["Favorites"])


@router.post("/favorites")
def add_favorite(
    user_id: int,
    movie_id: str,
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

    favorite = Favorite(
        user_id=user_id,
        movie_id=movie_id
    )

    db.add(favorite)
    db.commit()

    return {
        "success": True,
        "message": "Movie added to favorites"
    }


@router.get("/favorites")
def get_favorites(
    user_id: int,
    db: Session = Depends(get_db)
):
    favorites = db.query(Favorite).filter(
        Favorite.user_id == user_id
    ).all()

    return {
        "success": True,
        "data": favorites
    }