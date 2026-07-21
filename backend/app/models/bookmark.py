"""
Bookmarks table.
One row per (student, posting) pair — a student saving a job/internship
to review later, without applying yet.
"""

from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Bookmark(Base):
    __tablename__ = "bookmarks"
    __table_args__ = (
        UniqueConstraint("student_id", "posting_id", name="uq_student_posting_bookmark"),
    )

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    posting_id = Column(Integer, ForeignKey("job_postings.id", ondelete="CASCADE"), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    student = relationship("Student", back_populates="bookmarks")
    posting = relationship("JobPosting", back_populates="bookmarks")