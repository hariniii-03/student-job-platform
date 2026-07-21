"""
Importing every model here ensures they're all registered on
`Base.metadata` before anything calls `create_all()` -- SQLAlchemy only
knows about a table once its model class has been imported somewhere.

Anywhere else in the app, prefer importing specific models directly,
e.g. `from app.models.student import Student`. This file exists for
metadata registration and for convenience imports like
`from app.models import Student, Company`.
"""

from app.models.user import User
from app.models.student import Student
from app.models.company import Company
from app.models.skill import Skill, StudentSkill
from app.models.certification import Certification
from app.models.project import Project
from app.models.experience import Experience
from app.models.posting import JobPosting, PostingSkill
from app.models.application import Application
from app.models.notification import Notification
from app.models.bookmark import Bookmark

__all__ = [
    "User",
    "Student",
    "Company",
    "Skill",
    "StudentSkill",
    "Certification",
    "Project",
    "Experience",
    "JobPosting",
    "PostingSkill",
    "Application",
    "Notification",
    "Bookmark",
]