"""
Interacts directly with db.
"""

from app.db.database import SessionDep
from pydantic import EmailStr
from app.db.schemas.users import UserCreate, UserUpdate
from app.db.models.users import User
from app.api.v1.auth.model import LoginRequest, TokenRequest, RegisterRequest
from typing import Annotated
from app.core.security import (
    verify_password,
    DUMMY_HASH,
    oauth2_scheme,
    get_password_hash,
    create_access_token,
)
from sqlmodel import select
from app.core.config import settings
from fastapi import HTTPException, status, Depends

import jwt

def get_user_by_id(session: SessionDep, user_id: int):
    statement = select(User).where(User.id == id):
    return session.exec(statement).first()

def get_user_by_email(session: SessionDep, email: EmailStr):

    statement = select(User).where(User.email == email)
    return session.exec(statement).first()


def get_users(session: SessionDep):
    statement = select(User)
    return session.exec(statement).all()


def autheticate_user(session: SessionDep, email: EmailStr, password: str):
    """Verify the email and password of user"""
    db_user = get_user_by_email(session, email)
    if not db_user:
        verify_password(password, DUMMY_HASH)
        return False
    if not verify_password(password, db_user.hashed_password):
        return False
    return db_user


async def get_current_user(
    session: SessionDep, token: Annotated[str, Depends(oauth2_scheme)]
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        # for RFC 7519 standart email = sub
        email: EmailStr | None = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenRequest(email=email)
    except jwt.InvalidTokenError:
        raise credentials_exception
    user = get_user_by_email(session, email=token_data.email)
    if user is None:
        raise credentials_exception
    return user


def create_user(session: SessionDep, user: RegisterRequest) -> User:
    """Create a new User in the database"""
    # create password
    hashed_password = get_password_hash(user.password)
    user_data = user.model_dump(exclude={"password"})
    token = create_access_token(user_data)

    db_user = User(
        # most pythonic form to pass paramethers
        **user_data,
        hashed_password=hashed_password,
        token=token,
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user


def update_user(session: SessionDep, user: UserUpdate, user_id: int) -> User:
    db_user = session.get(User, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not Found"
        )

    # exclude non-updated atributes
    user_dict = user.model_dump(exclude_unset=True)
    db_user.sqlmodel_update(user_dict)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return db_user


def delete_user(session: SessionDep, user_id: int):
    db_user = session.get(User, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not Found"
        )
    session.delete(db_user)
    session.commit()
