"""
Experience table.
One row per past job/internship a student has held. `company_name` is
free text (not a foreign key to Companies) because a student's past
employer usually isn't a company registered on this platform.
"""

from sqlalchemy import Column, Integer, String, Text, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Experience(Base):
    __tablename__ = "experience"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)

    company_name = Column(String, nullable=False)
    role_title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    is_current = Column(Boolean, default=False, nullable=False)

    student = relationship("Student", back_populates="experience")