"""
SQLAlchemy engine + session factory.
Every request gets its own DB session via the `get_db` dependency,
which is injected into path operation functions with `Depends(get_db)`.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import settings

engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# All ORM models (created in later modules) will inherit from this Base.
Base = declarative_base()


def get_db():
    """FastAPI dependency: yields a DB session and always closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
