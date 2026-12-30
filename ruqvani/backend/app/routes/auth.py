from fastapi import APIRouter, Depends, status, HTTPException, Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from .. import database, schemas, models, utils, oauth2
from ..database import get_db
from ..models import User
from ..utilis import verify
from ..oauth2 import create_access_token

router = APIRouter(tags=['Authentication'])


@router.post("/login")
def login(db: Session=Depends(get_db), user_credentials :OAuth2PasswordRequestForm=Depends()):
    user = db.query(User).filter(User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid Credentials!")

    if not verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid Credentials!")

    access_token = create_access_token(data={"user.id":user.id})

    return {"access_token": access_token, "token_type":"bearer"}

                                             

    