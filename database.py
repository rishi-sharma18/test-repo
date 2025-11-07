"""Database configuration for SQLite using SQLAlchemy.

This module sets up the SQLAlchemy engine, session factory, and declarative
base model. A dedicated function is exposed for dependency injection in the
routers.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./users.db"

# Create the SQLAlchemy engine. SQLite requires
# ``check_same_thread`` set to ``False`` when using it in
# a multi‑threaded context such as Uvicorn.
engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}  # pragma: no cover
)

# Session local for dependencies
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


# Dependency used in routers
from fastapi import Depends
from sqlalchemy.orm import Session


def get_db() -> Session:
    """Yield a SQLAlchemy Session and close it after use.

    This can be used as a FastAPI dependency with ``Depends``.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
