# XML Validator - Quick Start Guide (Simplified Version)

Get the XML Validator application running in 5 minutes! **No Redis or complex background jobs required.**

## Prerequisites

- Docker and Docker Compose installed
- OR: Python 3.11+, Node.js 18+, PostgreSQL

## Option 1: Docker (Easiest - Recommended)

### 1. Clone and Navigate
```bash
cd XMLvalidator
```

### 2. Start Everything
```bash
docker-compose up -d
```

### 3. Access the Application

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

### 4. Create Your Account

1. Open http://localhost:5173
2. Click "Register"
3. Enter your email and password
4. Click "Create Account"
5. Login with your credentials

### 5. Validate Your First XML

1. Go to "Validate XML" page
2. Upload an XML file or paste a URL
3. Click "Validate"
4. View results!

## Option 2: Manual Setup

### Backend

```bash
# 1. Set up backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 2. Configure environment
copy .env.example .env
# Edit .env with your database credentials

# 3. Run migrations
alembic upgrade head

# 4. Start server
uvicorn app.main:app --reload
```

### Frontend (New Terminal)

```bash
# 1. Set up frontend
cd frontend
npm install

# 2. Start dev server
npm run dev
```

## Testing the API

### Using Swagger UI:

1. Open http://localhost:8000/docs
2. Click "Authorize" button
3. Register and login to get token
4. Test all endpoints interactively

## Sample XML Files

Test with these sample XML files located in `pythonDataValidationScipts/fixtures/`:

- `sample1.xml` - Valid XML with person records
- `SampleData1.xml` - Valid XML with multiple records
- `invalidSample.xml` - Invalid XML for testing error handling

## Common Commands

```bash
# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Restart a service
docker-compose restart backend

# Run tests
cd backend && pytest
cd frontend && npm test

# Check health
curl http://localhost:8000/health
```

## What's Running?

When you start with Docker Compose, these services run:

- **PostgreSQL** (port 5432) - Database
- **FastAPI Backend** (port 8000) - API server
- **React Frontend** (port 5173) - Web interface

**That's it!** No Redis, no Celery workers, no complex setup.

## Next Steps

1. **Explore Features:**
   - Dashboard - View analytics
   - Validate XML - Upload files or URLs
   - History - Browse past validations
   - Profile - Manage your account

2. **Read Documentation:**
   - `README.md` - Full documentation
   - `plan.md` - Technical specifications

---

**Enjoy validating XML! **
