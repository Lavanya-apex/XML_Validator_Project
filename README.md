# XML Validator - Simplified Full Stack Application

A modern XML validation platform with React frontend and FastAPI backend. **Simplified version** - no complex background jobs or scheduling required!

## Features

- **User Authentication**: JWT-based authentication with secure password hashing
- **XML Validation**: 
  - Upload XML files for validation
  - Validate XML from URLs
  - Batch validation from Excel files
  - Check required elements
  - Validate data types
- **Validation History**: View, search, and filter past validations
- **Analytics Dashboard**: Metrics and visualization charts
- **REST API**: Full-featured API with auto-generated documentation

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **PostgreSQL** - Primary database
- **SQLAlchemy** - ORM
- **Alembic** - Database migrations
- **JWT** - Authentication
- **Pydantic** - Data validation

### Frontend
- **React 18** with TypeScript
- **Vite** - Build tool
- **React Router** - Navigation
- **TanStack Query** - Server state management
- **Zustand** - Client state management
- **Tailwind CSS** - Styling
- **Recharts** - Data visualization

## Quick Start

### Option 1: Docker (Recommended)

```bash
# Start all services
docker-compose up -d

# Access the application
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Manual Setup

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
copy .env.example .env
# Edit .env with your database credentials

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - User registration
- `POST /api/v1/auth/login` - Login
- `POST /api/v1/auth/refresh` - Refresh access token

### Validations
- `POST /api/v1/validations/file` - Upload XML file
- `POST /api/v1/validations/url` - Validate XML from URL
- `POST /api/v1/validations/excel-batch` - Batch validation
- `GET /api/v1/validations/` - List validations (paginated)
- `GET /api/v1/validations/{id}` - Get validation details
- `DELETE /api/v1/validations/{id}` - Delete validation

### Analytics
- `GET /api/v1/analytics/dashboard` - Dashboard metrics
- `GET /api/v1/analytics/trends` - Trend data
- `GET /api/v1/analytics/errors` - Error analysis

### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update profile
- `PUT /api/v1/users/me/password` - Change password

## Database Schema

### Users
- id, email, hashed_password, full_name, is_active, is_superuser, created_at, updated_at

### Validations
- id, user_id, validation_type, source, status, results (JSON), error_details (JSON), execution_time, created_at

### Validation Rules
- id, user_id, name, description, required_elements (JSON), element_types (JSON), created_at

## Development

### Running Tests

**Backend:**
```bash
cd backend
pytest
```

**Frontend:**
```bash
cd frontend
npm test
```

### Database Migrations

**Create a new migration:**
```bash
cd backend
alembic revision --autogenerate -m "Description"
```

**Apply migrations:**
```bash
alembic upgrade head
```

## Project Structure

```
XMLvalidator/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── api/v1/endpoints/  # API routes
│   │   ├── core/              # Configuration
│   │   ├── models/            # Database models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   └── main.py
│   ├── tests/                 # Backend tests
│   ├── migrations/            # Alembic migrations
│   └── requirements.txt
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API client
│   │   └── types/             # TypeScript types
│   └── package.json
├── pythonDataValidationScipts/ # Existing validation logic
├── docker-compose.yml          # Docker orchestration
└── README.md
```

## What's Different in This Simplified Version?

✅ **Removed:**
- Redis caching layer
- Celery background workers
- Scheduled/automated validations
- Complex job queuing

✅ **Kept:**
- All manual validation features
- User authentication
- Validation history
- Analytics dashboard
- Complete REST API

This makes deployment easier and reduces infrastructure requirements!

## Deployment

### Docker on VPS

1. Install Docker and Docker Compose
2. Clone repository
3. Configure .env files
4. Run `docker-compose up -d`
5. Set up Nginx reverse proxy with SSL

See `DEPLOYMENT_GUIDE.md` for detailed instructions.

## Troubleshooting

**Database connection errors:**
- Verify PostgreSQL is running
- Check database credentials in .env

**Frontend can't connect to backend:**
- Verify backend is running on port 8000
- Check VITE_API_URL in frontend/.env

## Support

For support or questions, open an issue on GitHub.

## License

MIT License

---

**Version:** 1.0.0 (Simplified)  
**Last Updated:** December 2025
