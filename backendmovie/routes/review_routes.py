from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Review, User
from schemas import ReviewCreate, ReviewUpdate
from auth import verify_token

router = APIRouter()


def get_user(token: str, db: Session):
    payload = verify_token(token)
    if not payload:
        return None

    return db.query(User).filter(User.id == payload["user_id"]).first()


# CREATE REVIEW
@router.post("/reviews")
def create_review(data: ReviewCreate, token: str, db: Session = Depends(get_db)):
    user = get_user(token, db)

    review = Review(
        user_id=user.id,
        movie_id=data.movie_id,
        rating=data.rating,
        review_text=data.review_text
    )

    db.add(review)
    db.commit()
    return review


# GET REVIEWS
@router.get("/reviews/{movie_id}")
def get_reviews(movie_id: str, skip: int = 0, limit: int = 10,
                db: Session = Depends(get_db)):

    return db.query(Review)\
        .filter(Review.movie_id == movie_id)\
        .offset(skip)\
        .limit(limit)\
        .all()


# UPDATE REVIEW
@router.put("/reviews/{review_id}")
def update_review(review_id: int, data: ReviewUpdate,
                  token: str, db: Session = Depends(get_db)):

    user = get_user(token, db)

    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        raise HTTPException(status_code=404)

    if review.user_id != user.id:
        raise HTTPException(status_code=403)

    review.rating = data.rating
    review.review_text = data.review_text

    db.commit()
    return review


# DELETE REVIEW
@router.delete("/reviews/{review_id}")
def delete_review(review_id: int,
                  token: str,
                  db: Session = Depends(get_db)):

    user = get_user(token, db)

    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        raise HTTPException(status_code=404)

    if review.user_id != user.id:
        raise HTTPException(status_code=403)

    db.delete(review)
    db.commit()

    return {"message": "deleted"}