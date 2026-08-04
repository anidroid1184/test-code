from pydantic import EmailStr
from sqlmodel import SQLModel
from datetime import datetime

class Token(SQLModel):
    access_token: str
    token_type: str

class LoginRequest(SQLModel):
    email: EmailStr

class RegisterRequest(SQLModel):
    first_name: str
    last_name: str
    date_birth: datetime
    addresss: str
    mobile_phone: str
    email: EmailStr
    password: str