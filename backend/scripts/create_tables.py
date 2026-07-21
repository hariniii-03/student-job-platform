"""
Creates every table defined in app/models against the database in
DATABASE_URL. Run this once (or whenever you add a new model) with:

    python -m scripts.create_tables
"""

from app.core.database import Base, engine
from app import models  # noqa: F401 -- import triggers model registration on Base.metadata


def main():
    print(f"Connecting to: {engine.url}")
    Base.metadata.create_all(bind=engine)
    print("All tables created successfully:")
    for table_name in Base.metadata.tables:
        print(f"  - {table_name}")


if __name__ == "__main__":
    main()