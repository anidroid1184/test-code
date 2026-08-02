from sqlmodel import create_engine, text, SQLModel, Session
from fastapi import Depends
from typing import Annotated
from app.core.config import settings

engine = create_engine(settings.DATABASE_URL, echo=settings.ECHO_ENGINE)


def create_db_and_tables():
    """
    Run during API initialization, if tables don't
    exists, will create them
    """
    print("tables created")
    SQLModel.metadata.create_all(engine)


def get_session():
    """
    create a new session per request.
    """
    print("session created")
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]