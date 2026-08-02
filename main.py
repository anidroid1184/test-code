from fastapi import FastAPI, Depends

from typing import Annotated
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import create_db_and_tables

from app.core.config import settings

from contextlib import asynccontextmanager

# routers
from app.api.v1.endpoints import users
# tables to be charged
import app.db.models


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=settings.ALLOW_ORIGINS,
    allow_methods=settings.ALLOW_METHODS,
    allow_headers=settings.ALLOW_HEADERS,
)

app.include_router(users.router)
