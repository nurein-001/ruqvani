from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class CreateUser(BaseModel):
    first_name: str
    last_name:str
    username: str
    email: EmailStr
    age: int
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    date_joined = datetime

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    email : EmailStr
    password : str
   


class Token(BaseModel):
    access_token : str
    token_type : str


class TokenData(BaseModel):
    id : Optional[str] = None


