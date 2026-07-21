"""
Projects table.
One row per project a student adds to their profile.
`tech_stack` is a simple comma-separated string (e.g. "React, FastAPI,
PostgreSQL") rather than a separate junction table — projects need a
free-text tech list for display, not structured matching like Skills do.
"""

from sqlalchemy import Column, Integer, String, Text, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    tech_stack = Column(String, nullable=True)
    project_url = Column(String, nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)

    student = relationship("Student", back_populates="projects")