# Quick setup with default PostgreSQL configuration
# Edit the variables below if needed

$postgresUser = "postgres"
$postgresPassword = "admin"  # CHANGE THIS to your actual password
$postgresDb = "xmlvalidator_db"

Write-Host "`n🚀 XML Validator - Quick Setup`n" -ForegroundColor Cyan
Write-Host "Using PostgreSQL:" -ForegroundColor Yellow
Write-Host "  User: $postgresUser"
Write-Host "  Database: $postgresDb`n"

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

# Database Configuration - PostgreSQL
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_USER=$postgresUser
POSTGRES_PASSWORD=$postgresPassword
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
$env:PGPASSWORD = $postgresPassword
try {
    $result = psql -U $postgresUser -h localhost -p 5432 -lqt 2>&1 | Select-String -Pattern $postgresDb
    
    if ($result) {
        Write-Host "✅ Database '$postgresDb' already exists" -ForegroundColor Green
    } else {
        psql -U $postgresUser -h localhost -p 5432 -c "CREATE DATABASE $postgresDb;" 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ Database created successfully" -ForegroundColor Green
        } else {
            Write-Host "⚠️  Could not create database. You may need to create it manually:" -ForegroundColor Yellow
            Write-Host "  psql -U $postgresUser -c `"CREATE DATABASE $postgresDb;`"" -ForegroundColor White
        }
    }
} catch {
    Write-Host "⚠️  PostgreSQL connection issue. Please ensure:" -ForegroundColor Yellow
    Write-Host "  1. PostgreSQL is running" -ForegroundColor White
    Write-Host "  2. Password is correct (edit setup-quick.ps1 line 5)" -ForegroundColor White
    Write-Host "  3. Or create database manually with: psql -U $postgresUser" -ForegroundColor White
}
$env:PGPASSWORD = $null

# Setup backend
Write-Host "`nSetting up backend..." -ForegroundColor Yellow
Push-Location backend

# Activate virtual environment if exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activating virtual environment..." -ForegroundColor Yellow
    & .\venv\Scripts\Activate.ps1
} else {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    & .\venv\Scripts\Activate.ps1
}

# Install Python dependencies
Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
Write-Host "(This may take 2-3 minutes, please wait...)" -ForegroundColor Gray
pip install -r requirements.txt -q 2>&1 | Out-Null

# Run database migrations
Write-Host "Running database migrations..." -ForegroundColor Yellow
alembic upgrade head

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Backend setup complete!" -ForegroundColor Green
} else {
    Write-Host "⚠️  Migration error. Check if database is accessible." -ForegroundColor Yellow
}

Pop-Location

# Setup frontend
Write-Host "`nSetting up frontend..." -ForegroundColor Yellow
Push-Location frontend
Write-Host "Installing Node dependencies..." -ForegroundColor Yellow
Write-Host "(This may take 2-3 minutes, please wait...)" -ForegroundColor Gray
npm install 2>&1 | Out-Null

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Frontend setup complete!" -ForegroundColor Green
} else {
    Write-Host "⚠️  npm install had warnings (this is usually OK)" -ForegroundColor Yellow
}

Pop-Location

Write-Host "`n🎉 Setup Complete!" -ForegroundColor Green
Write-Host "`nTo start the application, run:" -ForegroundColor Cyan
Write-Host "  .\start-dev.ps1`n" -ForegroundColor White

Write-Host "Or manually in 2 terminals:" -ForegroundColor Yellow
Write-Host "  Terminal 1: cd backend; .\venv\Scripts\Activate.ps1; uvicorn app.main:app --reload"
Write-Host "  Terminal 2: cd frontend; npm run dev`n"

Write-Host "Access at: http://localhost:5173" -ForegroundColor Green
Write-Host "API Docs: http://localhost:8000/docs`n" -ForegroundColor Green

