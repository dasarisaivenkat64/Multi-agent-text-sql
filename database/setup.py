"""
Database setup and initialization
"""
from sqlalchemy import create_engine
from database.models import Base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///ecommerce.db')


def create_database():
    """Create database and tables"""
    engine = create_engine(DATABASE_URL, echo=False)
    Base.metadata.create_all(engine)
    print(f"Database created successfully at {DATABASE_URL}")
    return engine


def get_session():
    """Get database session"""
    from database.models import Base
    from sqlalchemy.orm import sessionmaker
    
    engine = create_engine(DATABASE_URL, echo=False)
    Session = sessionmaker(bind=engine)
    return Session()
