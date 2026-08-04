from sqlmodel import Field, SQLModel
from pydantic import EmailStr
from datetime import datetime, UTC
from typing import Optional

"""
We have four separated schemas that replicateds the live
cicle of the user
"""


class UserBase(SQLModel):
    """
    Base fields shared by all Users representations
    first_name: indexing for fast query
    date_bird: have to calculate like that cause utcnow
    it's deprecated
    """

    first_name: str = Field()
    last_name: str
    date_birth: datetime = Field(default_factory=lambda: datetime.now(UTC))
    address: str
    mobile_phone: str
    email: EmailStr
    session_active: bool

class User(UserBase, table=True):
    """
    Database table representation
    id: Pk - Optional allow autogenerate the id number.
    hashed_password: returned later than process the request
    """

    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str
    token: Optional[str] = Field(default=None, nullable=True)

