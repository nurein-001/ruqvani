from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas import CreateUser, UserResponse
from ..database import get_db
from ..utilis import hash_password, verify
from ..models import User

router = APIRouter(prefix="/auth", tags=["users"])

@router.post("/register", response_model=UserResponse)
def register_user(user: CreateUser, db: Session = Depends(get_db)):

    hashed_password = hash_password(user.password)
    user.password = hashed_password

    new_user = User(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


