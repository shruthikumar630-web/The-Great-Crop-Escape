"""
Initialize database with sample data
Run this once when setting up the application
"""

from app import app, db
from database.init_db import init_database

if __name__ == '__main__':
    init_database(app, db)
    print("\n✅ Database initialization complete!")
    print("\nYou can now run: python app.py")