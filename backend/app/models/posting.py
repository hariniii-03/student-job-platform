"""
JobPosting covers BOTH the "Jobs" and "Internships" entities from the
spec, distinguished by `posting_type`. See the Module 2 design notes
for why — same fields, same relationships (Applications, Bookmarks,
required Skills), so one table avoids duplicating all of that.

PostingSkill is the junction table for the many-to-many relationship
between JobPostings and Skills (a posting requires many skills, a
skill is required by many postings). `is_required` distinguishes a
must-have skill from a nice-to-have, which the matching algorithm
(Module 8) will weight differently.
"""

from sqlalchemy import (
    Column, Integer, String, Text, Numeric, Date, DateTime,
    ForeignKey, Enum, Boolean, UniqueConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base
from app.models.enums import PostingType, PostingStatus


class JobPosting(Base):
    __tablename__ = "job_postings"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id", ondelete="CASCADE"), nullable=False)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    posting_type = Column(Enum(PostingType), nullable=False)
    status = Column(Enum(PostingStatus), default=PostingStatus.OPEN, nullable=False)

    location = Column(String, nullable=True)
    compensation = Column(String, nullable=True)          # free text, e.g. "$3000/month" or "12 LPA"
    min_cgpa = Column(Numeric(3, 2), nullable=True)
    preferred_education = Column(String, nullable=True)    # matched against Student.degree / field_of_study
    min_experience_years = Column(Integer, default=0, nullable=False)

    application_deadline = Column(Date, nullable=True)
    posted_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    company = relationship("Company", back_populates="postings")
    required_skills = relationship("PostingSkill", back_populates="posting", cascade="all, delete-orphan")
    applications = relationship("Application", back_populates="posting", cascade="all, delete-orphan")
    bookmarks = relationship("Bookmark", back_populates="posting", cascade="all, delete-orphan")


class PostingSkill(Base):
    __tablename__ = "posting_skills"
    __table_args__ = (
        UniqueConstraint("posting_id", "skill_id", name="uq_posting_skill"),
    )

    id = Column(Integer, primary_key=True, index=True)
    posting_id = Column(Integer, ForeignKey("job_postings.id", ondelete="CASCADE"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    is_required = Column(Boolean, default=True, nullable=False)

    posting = relationship("JobPosting", back_populates="required_skills")
    skill = relationship("Skill", back_populates="posting_links")