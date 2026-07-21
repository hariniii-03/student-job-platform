"""
UserOut is what /me (and later endpoints) return to the client.
Deliberately excludes password_hash — Pydantic's from_attributes mode
reads it off the User model, but since it's not listed as a field
here, it never makes it into the JSON response.
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr

from app.models.enums import UserRole


class UserOut(BaseModel):
    id: int
    email: EmailStr
    role: UserRole
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True