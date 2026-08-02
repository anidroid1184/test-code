from app.db.database import SessionDep
from app.db.schemas.users import UserCreate, UserPublic
from app.db.models.users import UserBase, User


def create_user(session: SessionDep, user: UserCreate) -> User:
    """Create a new User in the database"""
    # validate instance
    db_user = User.model_validate(user)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user
