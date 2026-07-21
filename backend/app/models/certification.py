"""
Certifications table.
One row per certification a student adds to their profile
(e.g. "AWS Certified Cloud Practitioner").
"""

from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Certification(Base):
    __tablename__ = "certifications"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)

    name = Column(String, nullable=False)
    issuing_organization = Column(String, nullable=True)
    issue_date = Column(Date, nullable=True)
    credential_url = Column(String, nullable=True)

    student = relationship("Student", back_populates="certifications")