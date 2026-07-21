"""
Two jobs live here:
1. Password hashing/verification (bcrypt via passlib) — we NEVER store
   plaintext passwords, only the hash.
2. JWT creation/decoding — used to issue a token on login/register and
   to verify it on every protected request.
"""

from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """
    `data` should contain at least {"sub": user.email}. We also stash
    the user's role and id so protected routes can check permissions
    without an extra DB lookup on every request.
    """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict:
    """Raises jose.JWTError if the token is invalid, expired, or tampered with."""
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])