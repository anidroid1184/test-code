from sqlmodel import Field, SQLModel
from datetime import datetime, UTC
from typing import Optional
from .token import Token


class User(SQLModel, table=True):
    """
    id: Pk - Optional allow autogenerate the id number.
    date_bird - have to calculate like that cause utcnow
    it's deprecated

    """

    id: Optional[int] = Field(default=None, primary_key=True)
    first_name: str
    last_name: str
    date_bird: datetime = Field(default_factory=lambda: datetime.now(UTC))
    address: str
    token: Optional[Token]
    password: str
    mobile_phone: str
    email: str


class UserInDB(User):
    hashed_password: str
