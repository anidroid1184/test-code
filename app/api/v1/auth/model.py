from pydantic import EmailStr
from sqlmodel import SQLModel
from datetime import datetime
from typing import Optional, List
from app.db.schemas.users import UserPublic
from app.db.models.users import User


class Token(SQLModel):
    access_token: str
    token_type: str


class LoginRequest(SQLModel):
    email: EmailStr
    password: str


class TokenRequest(SQLModel):
    email: EmailStr


class RegisterRequest(SQLModel):
    first_name: str
    last_name: str
    date_birth: datetime
    addresss: str
    mobile_phone: str
    email: EmailStr
    password: str
    

class RegisterResponse(SQLModel):
    first_name: str
    last_name: str
    date_birth: datetime
    addresss: str
    mobile_phone: str
    email: EmailStr
    # password: str


class LoginResponse(SQLModel):
    user: Optional[User]
    token: Optional[Token]


class ListUserByID(SQLModel):
    id: int
    first_name: str
    last_name: str
    date_birth: datetime
    addresss: str
    mobile_phone: str
    email: EmailStr
    session_active: bool

    
    