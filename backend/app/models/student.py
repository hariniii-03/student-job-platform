"""
Students table.
One row per student, linked 1:1 to a User. Holds profile + education
fields directly (see Module 2 design notes on why Education isn't its
own table) and is the parent of Skills, Certifications, Projects,
Experience, Applications, and Bookmarks.
"""

from sqlalchemy import Column, Integer, String, Text, Numeric, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)

    full_name = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    bio = Column(Text, nullable=True)

    # --- Education (kept as columns, not a separate table — see design notes) ---
    degree = Column(String, nullable=True)              # e.g. "B.Tech Computer Science"
    institution = Column(String, nullable=True)
    field_of_study = Column(String, nullable=True)
    graduation_year = Column(Integer, nullable=True)
    cgpa = Column(Numeric(3, 2), nullable=True)          # e.g. 8.75

    # --- Preferences (used directly by the matching algorithm, Module 8) ---
    preferred_location = Column(String, nullable=True)
    preferred_role = Column(String, nullable=True)

    # --- Resume (file itself is uploaded in Module 10; this just stores the path/URL) ---
    resume_url = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # --- Relationships ---
    user = relationship("User", back_populates="student")
    skills = relationship("StudentSkill", back_populates="student", cascade="all, delete-orphan")
    certifications = relationship("Certification", back_populates="student", cascade="all, delete-orphan")
    projects = relationship("Project", back_populates="student", cascade="all, delete-orphan")
    experience = relationship("Experience", back_populates="student", cascade="all, delete-orphan")
    applications = relationship("Application", back_populates="student", cascade="all, delete-orphan")
    bookmarks = relationship("Bookmark", back_populates="student", cascade="all, delete-orphan")