"""
Applications table.
One row per (student, posting) pair — a student applying to a job or
internship. `match_score` freezes the computed match percentage
(Module 8) at the moment of application, so it doesn't silently change
later if the student edits their profile or the posting is edited.
"""

from sqlalchemy import Column, Integer, Numeric, DateTime, ForeignKey, Enum, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base
from app.models.enums import ApplicationStatus


class Application(Base):
    __tablename__ = "applications"
    __table_args__ = (
        # A student can only apply once to a given posting.
        UniqueConstraint("student_id", "posting_id", name="uq_student_posting_application"),
    )

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    posting_id = Column(Integer, ForeignKey("job_postings.id", ondelete="CASCADE"), nullable=False)

    status = Column(Enum(ApplicationStatus), default=ApplicationStatus.APPLIED, nullable=False)
    match_score = Column(Numeric(5, 2), nullable=True)     # e.g. 89.00 (%)

    applied_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    student = relationship("Student", back_populates="applications")
    posting = relationship("JobPosting", back_populates="applications")