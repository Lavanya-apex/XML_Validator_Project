# Setup script for PostgreSQL-based local development

Write-Host "`n🚀 XML Validator - PostgreSQL Setup`n" -ForegroundColor Cyan

# Get PostgreSQL credentials
Write-Host "PostgreSQL Configuration" -ForegroundColor Yellow
Write-Host "========================`n" -ForegroundColor Yellow

$postgresUser = Read-Host "PostgreSQL username (default: postgres)"
if ([string]::IsNullOrWhiteSpace($postgresUser)) { $postgresUser = "postgres" }

$postgresPassword = Read-Host "PostgreSQL password" -AsSecureString
$postgresPasswordPlain = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto([System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($postgresPassword))

$postgresDb = Read-Host "Database name (default: xmlvalidator_db)"
if ([string]::IsNullOrWhiteSpace($postgresDb)) { $postgresDb = "xmlvalidator_db" }

# Create backend .env file
Write-Host "`nCreating backend .env file..." -ForegroundColor Yellow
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

# Database Configuration - PostgreSQL
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=$postgresUser
POSTGRES_PASSWORD=$postgresPasswordPlain
POSTGRES_DB=$postgresDb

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

# Create PostgreSQL database
Write-Host "`nCreating PostgreSQL database..." -ForegroundColor Yellow
$env:PGPASSWORD = $postgresPasswordPlain
$createDbCmd = "CREATE DATABASE $postgresDb;"

try {
    # Check if database exists
    $checkDb = psql -U $postgresUser -h localhost -p 5432 -lqt | Select-String -Pattern $postgresDb
    
    if ($checkDb) {
        Write-Host "⚠️  Database '$postgresDb' already exists" -ForegroundColor Yellow
    } else {
        # Create database
        psql -U $postgresUser -h localhost -p 5432 -c $createDbCmd
        Write-Host "✅ Database created successfully" -ForegroundColor Green
    }
} catch {
    Write-Host "⚠️  Could not create database automatically" -ForegroundColor Yellow
    Write-Host "Please create it manually with:" -ForegroundColor Yellow
    Write-Host "  psql -U $postgresUser" -ForegroundColor White
    Write-Host "  CREATE DATABASE $postgresDb;" -ForegroundColor White
}

Remove-Item Env:\PGPASSWORD

# Setup backend
Write-Host "`nSetting up backend..." -ForegroundColor Yellow
cd backend

# Activate virtual environment if exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    & .\venv\Scripts\Activate.ps1
}

# Install Python dependencies
Write-Host "Installing Python dependencies (this may take a few minutes)..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet

# Run database migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
alembic upgrade head

Write-Host "`n✅ Backend setup complete!" -ForegroundColor Green

cd ..

# Setup frontend
Write-Host "`nSetting up frontend..." -ForegroundColor Yellow
cd frontend
Write-Host "Installing Node dependencies (this may take a few minutes)..." -ForegroundColor Yellow
npm install

Write-Host "`n✅ Frontend setup complete!" -ForegroundColor Green

cd ..

Write-Host "`n🎉 Setup Complete!" -ForegroundColor Green
Write-Host "`nYou now have two options to start the application:`n" -ForegroundColor Cyan

Write-Host "Option 1 - Start everything manually (2 terminals):" -ForegroundColor Yellow
Write-Host "  Terminal 1: cd backend && .\venv\Scripts\Activate.ps1 && uvicorn app.main:app --reload"
Write-Host "  Terminal 2: cd frontend && npm run dev"

Write-Host "`nOption 2 - Use the start script:" -ForegroundColor Yellow
Write-Host "  .\start-dev.ps1"

Write-Host "`nAccess the application at:" -ForegroundColor Cyan
Write-Host "  Frontend: http://localhost:5173" -ForegroundColor Green
Write-Host "  Backend: http://localhost:8000" -ForegroundColor Green
Write-Host "  API Docs: http://localhost:8000/docs`n" -ForegroundColor Green

