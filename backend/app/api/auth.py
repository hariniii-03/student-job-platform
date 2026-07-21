"""
Auth routes. Registration creates a User plus its matching Student or
Company profile in one transaction — if creating the profile fails,
the whole thing rolls back rather than leaving an orphaned User.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import create_access_token
from app.crud.user import get_user_by_email, create_user, authenticate_user
from app.api.deps import get_current_user
from app.models.student import Student
from app.models.company import Company
from app.models.user import User
from app.models.enums import UserRole
from app.schemas.auth import RegisterRequest, LoginRequest, Token
from app.schemas.user import UserOut

router = APIRouter()


@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if get_user_by_email(db, payload.email):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    user = create_user(db, email=payload.email, password=payload.password, role=payload.role)

    if payload.role == UserRole.STUDENT:
        db.add(Student(user_id=user.id, full_name=payload.full_name))
    elif payload.role == UserRole.COMPANY:
        db.add(Company(user_id=user.id, company_name=payload.company_name))
    # ADMIN accounts are created directly in the database by a trusted operator,
    # not through public self-registration — no profile row needed either way.

    db.commit()

    access_token = create_access_token(data={"sub": user.email, "role": user.role.value, "user_id": user.id})
    return Token(access_token=access_token)


@router.post("/login", response_model=Token)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = authenticate_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )

    access_token = create_access_token(data={"sub": user.email, "role": user.role.value, "user_id": user.id})
    return Token(access_token=access_token)


@router.get("/me", response_model=UserOut)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user