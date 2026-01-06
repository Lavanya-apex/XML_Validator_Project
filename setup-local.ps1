# Setup script for local development (no Docker needed)

Write-Host "`n🚀 XML Validator - Local Setup`n" -ForegroundColor Cyan

# Create backend .env file
Write-Host "Creating backend .env file..." -ForegroundColor Yellow
$backendEnv = @"
# Application Settings
APP_NAME=XML Validator API
APP_VERSION=1.0.0
API_V1_PREFIX=/api/v1
DEBUG=True

# Security
SECRET_KEY=dev-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Database Configuration - SQLite for local development
DATABASE_URL=sqlite:///./xmlvalidator.db

# CORS Origins
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:5173"]

# File Upload Settings
MAX_UPLOAD_SIZE=10485760

# Pagination
DEFAULT_PAGE_SIZE=50
MAX_PAGE_SIZE=100
"@
$backendEnv | Out-File -FilePath "backend\.env" -Encoding UTF8
Write-Host "✅ Backend .env created" -ForegroundColor Green

# Create frontend .env file
Write-Host "Creating frontend .env file..." -ForegroundColor Yellow
$frontendEnv = "VITE_API_URL=http://localhost:8000"
$frontendEnv | Out-File -FilePath "frontend\.env" -Encoding UTF8
Write-Host "✅ Frontend .env created" -ForegroundColor Green

# Setup backend
Write-Host "`nSetting up backend..." -ForegroundColor Yellow
cd backend

# Activate virtual environment if exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    & .\venv\Scripts\Activate.ps1
}

# Install Python dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# Run database migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
alembic upgrade head

Write-Host "`n✅ Backend setup complete!" -ForegroundColor Green
Write-Host "`nTo start the backend, run:" -ForegroundColor Cyan
Write-Host "  cd backend" -ForegroundColor White
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "  uvicorn app.main:app --reload" -ForegroundColor White

cd ..

# Setup frontend
Write-Host "`nSetting up frontend..." -ForegroundColor Yellow
cd frontend
Write-Host "Installing Node dependencies..." -ForegroundColor Yellow
npm install

Write-Host "`n✅ Frontend setup complete!" -ForegroundColor Green
Write-Host "`nTo start the frontend, run:" -ForegroundColor Cyan
Write-Host "  cd frontend" -ForegroundColor White
Write-Host "  npm run dev" -ForegroundColor White

cd ..

Write-Host "`n🎉 Setup Complete!" -ForegroundColor Green
Write-Host "`nYou now have two options to start the application:`n" -ForegroundColor Cyan

Write-Host "Option 1 - Start everything manually (2 terminals):" -ForegroundColor Yellow
Write-Host "  Terminal 1: cd backend && .\venv\Scripts\Activate.ps1 && uvicorn app.main:app --reload"
Write-Host "  Terminal 2: cd frontend && npm run dev"

Write-Host "`nOption 2 - Use the start script:" -ForegroundColor Yellow
Write-Host "  .\start-dev.ps1"

Write-Host "`nAccess the application at: http://localhost:5173" -ForegroundColor Green
Write-Host "API documentation at: http://localhost:8000/docs`n" -ForegroundColor Green

