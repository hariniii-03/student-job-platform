"""
Skills table: a master, de-duplicated list of skill names (e.g. "Python",
"React") shared across the whole platform — both students and job
postings reference the same Skill rows.

StudentSkill is the junction table implementing the many-to-many
relationship between Students and Skills (a student has many skills,
a skill belongs to many students).
"""

from sqlalchemy import Column, Integer, String, ForeignKey, Enum, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base
from app.models.enums import ProficiencyLevel


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False, index=True)

    student_links = relationship("StudentSkill", back_populates="skill", cascade="all, delete-orphan")
    posting_links = relationship("PostingSkill", back_populates="skill", cascade="all, delete-orphan")


class StudentSkill(Base):
    __tablename__ = "student_skills"
    __table_args__ = (
        # A student can't have the same skill listed twice.
        UniqueConstraint("student_id", "skill_id", name="uq_student_skill"),
    )

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id", ondelete="CASCADE"), nullable=False)
    proficiency = Column(Enum(ProficiencyLevel), nullable=True)

    student = relationship("Student", back_populates="skills")
    skill = relationship("Skill", back_populates="student_links")