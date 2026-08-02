from app.db.database import SessionDep
from fastapi import APIRouter, HTTPException
from app.db.schemas.users import UserPublic, UserCreate
from app.api.v1.services.users import create_user
from sqlmodel import select


router = APIRouter(prefix="/v1", tags=["users"])

@router.post("/users/", response_model=UserPublic)
def register_user(session: SessionDep, user: UserCreate):
    """Create a new User"""
    return create_user(session, user)

