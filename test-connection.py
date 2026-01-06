"""Test database connection"""
import sys
sys.path.insert(0, 'backend')

try:
    from app.core.config import settings
    from sqlalchemy import create_engine, text
    
    print("\n[OK] Config loaded")
    print(f"Database URL: {settings.DATABASE_URL[:50]}...")
    
    # Try to connect
    engine = create_engine(settings.DATABASE_URL)
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("\n[SUCCESS] Database connection working!")
        
        # Check if tables exist
        result = conn.execute(text("SELECT COUNT(*) FROM information_schema.tables WHERE table_name='users'"))
        count = result.scalar()
        if count > 0:
            print("[OK] Users table exists")
        else:
            print("[WARNING] Users table not found - run: alembic upgrade head")
    
except Exception as e:
    print(f"\n[ERROR] {type(e).__name__}: {e}")
    print("\nPossible fixes:")
    print("1. Check PostgreSQL is running")
    print("2. Verify backend/.env file has correct password")
    print("3. Ensure database 'xmlvalidator_db' exists")
    print("   Create it: psql -U postgres -c 'CREATE DATABASE xmlvalidator_db;'")
