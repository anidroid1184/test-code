from app.db.models.users import UserBase
from sqlmodel import SQLModel
from typing import Optional
from pydantic import EmailStr
from datetime import datetime


class UserCreate(UserBase):
    """Used for map register requests.
    Later than used its discard"""

    password: str


class UserPublic(UserBase):
    """Schema for public responses"""

    id: int


class UserUpdate(SQLModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_birth: Optional[datetime] = None
    address: Optional[str] = None
    mobile_number: Optional[str] = None
    email: Optional[EmailStr] = None
