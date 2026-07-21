"""
CRUD = Create/Read/Update/Delete. These functions are the only place
that should touch the `users` table directly with raw SQLAlchemy
queries — routes call these instead of writing db.query(...) inline,
so the query logic is reusable and testable on its own.
"""

from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.models.enums import UserRole


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def create_user(db: Session, email: str, password: str, role: UserRole) -> User:
    user = User(
        email=email,
        password_hash=hash_password(password),
        role=role,
    )
    db.add(user)
    db.flush()  # assigns user.id without committing yet — caller controls the transaction
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    """Returns the User if email+password are valid, otherwise None."""
    user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.password_hash):
        return None
    return user