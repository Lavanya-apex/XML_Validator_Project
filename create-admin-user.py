#!/usr/bin/env python
"""Create an admin user directly in the database"""

from passlib.context import CryptContext
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Configuration - UPDATE THESE
POSTGRES_USER = "postgres"
POSTGRES_PASSWORD = "admin"
POSTGRES_DB = "xmlvalidator_db"
DATABASE_URL = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@localhost:5432/{POSTGRES_DB}"

# User to create
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "admin123"
ADMIN_NAME = "Admin User"

# Password hasher
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_admin_user():
    engine = create_engine(DATABASE_URL)
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # Hash the password
        hashed_password = pwd_context.hash(ADMIN_PASSWORD)
        
        # Insert user
        session.execute(f"""
            INSERT INTO users (email, hashed_password, full_name, is_active, is_superuser)
            VALUES ('{ADMIN_EMAIL}', '{hashed_password}', '{ADMIN_NAME}', true, true)
        """)
        session.commit()
        
        print(f"✅ Admin user created successfully!")
        print(f"   Email: {ADMIN_EMAIL}")
        print(f"   Password: {ADMIN_PASSWORD}")
        print(f"\n🌐 Login at: http://localhost:5173")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nMake sure:")
        print("  1. Database exists")
        print("  2. Tables are created (run: alembic upgrade head)")
        print("  3. User doesn't already exist")
    finally:
        session.close()

if __name__ == "__main__":
    create_admin_user()

