
from app.db.models.users import UserBase
from sqlmodel import Field
from typing import Optional



class UserCreate(UserBase):
    """Used for map register requests.
    Later than used its discard"""

    password: str




class UserPublic(UserBase):
    """Schema for public responses"""

    id: int
