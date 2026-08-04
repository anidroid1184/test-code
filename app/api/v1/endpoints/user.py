from app.db.database import SessionDep
from fastapi import APIRouter, HTTPException, status
from app.db.models.users import User
from app.db.schemas.users import UserPublic, UserCreate, UserUpdate
from app.api.v1.auth.model import (
    Token,
    TokenRequest,
    LoginRequest,
    RegisterRequest,
    LoginResponse,
    RegisterResponse,
    ListUserByID
)
from app.services.users import (
    create_user,
    create_access_token,
    get_user_by_email,
    get_user_by_id,
    get_users,
    delete_user,
    autheticate_user,
)
from typing import List

router = APIRouter(prefix="/v1", tags=["users"])


@router.post(
    "/users/", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED
)
def register_user(session: SessionDep, user: RegisterRequest):
    """Create a new User"""
    existing_user = get_user_by_email(session=session, email=user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already created.",
        )
    db_user = create_user(session, user)

    return db_user


@router.post(
    "/users/login", response_model=LoginResponse, status_code=status.HTTP_200_OK
)
def login_user(session: SessionDep, credentials: LoginRequest):
    """Login User"""
    user = autheticate_user(
        session=session, email=credentials.email, password=credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email or password incorrect",
        )
    # for RFC 7519 standart email = sub
    access_token = create_access_token(data={"sub": user.email})
    user.token = access_token
    user.session_active = True
    session.add(user)
    session.commit()

    session.refresh(user)
    user = session.get(User, user.email)
    # ! Its unsecure return all data
    return LoginResponse(
        user=user, token=Token(access_token=access_token, token_type="bearer")
    )


@router.get(
    "users/{user_id)}", response_model=ListUserByID, status_code=status.HTTP_200_OK
)
def list_user(session: SessionDep, user_id: int):
    db_user = get_user_by_id(session, user_id)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User don't found"
        )
    return db_user


@router.get("/users", response_model=List[User], status_code=status.HTTP_200_OK)
def list_users(session: SessionDep, credentials: TokenRequest):
    db_users_list = get_users(session)
    if not db_users_list:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Users list don't found"
        )

    return db_users_list

@router.patch(
    "/users/{user_id}/", response_model=RegisterResponse, status_code=status.HTTP_200_OK
)
def update_user_by_id(session: SessionDep, user: UserUpdate, user_id: int):
    """Create a new User"""
    db_user = update_user_by_id(session, user, user_id)

    return db_user


@router.delete(
    "/users/{user_id}/", status_code=status.HTTP_200_OK
)
def delete_user_by_id(session: SessionDep, user_id: int):
    return delete_user(session, user_id)