"""
Request/response shapes for the auth endpoints. These are separate
from the SQLAlchemy models in app/models — Pydantic schemas define
what the API accepts and returns; models define what the database
stores. Keeping them separate means we can change one without
breaking the other (e.g. never accidentally return a password hash).
"""

from pydantic import BaseModel, EmailStr, field_validator, model_validator

from app.models.enums import UserRole


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    role: UserRole

    # Required only for students:
    full_name: str | None = None

    # Required only for companies:
    company_name: str | None = None

    @field_validator("password")
    @classmethod
    def password_min_length(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters long")
        return v

    @model_validator(mode="after")
    def require_role_specific_fields(self):
        # mode="after" runs unconditionally, even when full_name/company_name
        # were never sent in the request body at all (a plain field_validator
        # is skipped for unset fields that fall back to their default).
        if self.role == UserRole.STUDENT and not self.full_name:
            raise ValueError("full_name is required when role is 'student'")
        if self.role == UserRole.COMPANY and not self.company_name:
            raise ValueError("company_name is required when role is 'company'")
        return self


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"