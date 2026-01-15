"""
Initial migration to create all tables
"""
from app.models.base import engine, Base
from app.models.models import Source, Category, Product, Price, ParseLog


def create_tables():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)
    print("All tables created successfully!")


def drop_tables():
    """Drop all database tables"""
    Base.metadata.drop_all(bind=engine)
    print("All tables dropped!")


if __name__ == "__main__":
    create_tables()