# PowerShell Script to Create Migration ZIP
# This script creates a clean ZIP file for project migration

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "XML Validator - Migration ZIP Creator" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Get current directory
$sourceDir = Get-Location
$projectName = "XMLvalidator"
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$zipFileName = "${projectName}_Migration_${timestamp}.zip"
$zipPath = Join-Path (Split-Path $sourceDir -Parent) $zipFileName

Write-Host "[1] Preparing files for migration...`n" -ForegroundColor Yellow

# Create temporary directory for clean files
$tempDir = Join-Path $env:TEMP "XMLvalidator_temp_$timestamp"
$tempProjectDir = Join-Path $tempDir $projectName

Write-Host "    Creating temporary directory..." -ForegroundColor Gray
New-Item -ItemType Directory -Path $tempProjectDir -Force | Out-Null

# Define folders/files to exclude
$excludeFolders = @(
    "venv",
    ".venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    "dist",
    ".vite",
    ".git",
    "htmlcov",
    ".idea",
    ".vscode"
)

$excludeFiles = @(
    ".env",
    "*.pyc",
    "*.pyo",
    "*.pyd",
    "*.log",
    "*.db",
    "*.sqlite",
    "*.sqlite3",
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini"
)

Write-Host "[2] Copying project files (excluding build artifacts)...`n" -ForegroundColor Yellow

# Function to check if path should be excluded
function Should-Exclude($path) {
    $name = Split-Path $path -Leaf
    
    # Check folders
    foreach ($folder in $excludeFolders) {
        if ($name -eq $folder -or $path -like "*\$folder\*") {
            return $true
        }
    }
    
    # Check files
    foreach ($pattern in $excludeFiles) {
        if ($name -like $pattern) {
            return $true
        }
    }
    
    return $false
}

# Copy files recursively
$itemsCopied = 0
$itemsSkipped = 0

Get-ChildItem -Path $sourceDir -Recurse | ForEach-Object {
    $relativePath = $_.FullName.Substring($sourceDir.Path.Length + 1)
    $destinationPath = Join-Path $tempProjectDir $relativePath
    
    if (-not (Should-Exclude $_.FullName)) {
        if ($_.PSIsContainer) {
            New-Item -ItemType Directory -Path $destinationPath -Force | Out-Null
        } else {
            $parent = Split-Path $destinationPath -Parent
            if (-not (Test-Path $parent)) {
                New-Item -ItemType Directory -Path $parent -Force | Out-Null
            }
            Copy-Item $_.FullName -Destination $destinationPath -Force
            $itemsCopied++
            
            # Show progress for important files
            if ($relativePath -match "\.(py|ts|tsx|json|md|ps1|txt|ini)$") {
                Write-Host "    ✓ $relativePath" -ForegroundColor Green
            }
        }
    } else {
        $itemsSkipped++
    }
}

Write-Host "`n[3] Creating ZIP archive...`n" -ForegroundColor Yellow

# Create ZIP file
Add-Type -Assembly System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::CreateFromDirectory($tempDir, $zipPath, [System.IO.Compression.CompressionLevel]::Optimal, $false)

# Cleanup temp directory
Write-Host "[4] Cleaning up temporary files..." -ForegroundColor Yellow
Remove-Item -Path $tempDir -Recurse -Force

# Get ZIP file size
$zipSize = (Get-Item $zipPath).Length / 1MB

Write-Host "`n========================================" -ForegroundColor Green
Write-Host "✓ Migration ZIP Created Successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

Write-Host "`nStatistics:" -ForegroundColor Cyan
Write-Host "  Files copied:    $itemsCopied" -ForegroundColor White
Write-Host "  Items skipped:   $itemsSkipped" -ForegroundColor Gray
Write-Host "  ZIP file size:   $([math]::Round($zipSize, 2)) MB" -ForegroundColor White
Write-Host "`nLocation:" -ForegroundColor Cyan
Write-Host "  $zipPath" -ForegroundColor Yellow

Write-Host "`nExcluded from ZIP:" -ForegroundColor Cyan
Write-Host "  ✗ backend/venv/ (will be recreated)" -ForegroundColor Gray
Write-Host "  ✗ frontend/node_modules/ (will be recreated)" -ForegroundColor Gray
Write-Host "  ✗ __pycache__ folders (Python cache)" -ForegroundColor Gray
Write-Host "  ✗ .env files (contain secrets)" -ForegroundColor Gray
Write-Host "  ✗ Build artifacts and logs" -ForegroundColor Gray

Write-Host "`nIncluded in ZIP:" -ForegroundColor Cyan
Write-Host "  ✓ All source code (backend/app/, frontend/src/)" -ForegroundColor Green
Write-Host "  ✓ Database migrations (backend/migrations/)" -ForegroundColor Green
Write-Host "  ✓ Configuration files (requirements.txt, package.json)" -ForegroundColor Green
Write-Host "  ✓ Setup scripts (.ps1 files)" -ForegroundColor Green
Write-Host "  ✓ Documentation (.md files)" -ForegroundColor Green
Write-Host "  ✓ Environment examples (.env.example)" -ForegroundColor Green

Write-Host "`nNext Steps:" -ForegroundColor Cyan
Write-Host "  1. Transfer ZIP file to the new laptop" -ForegroundColor White
Write-Host "  2. Extract the ZIP file" -ForegroundColor White
Write-Host "  3. Follow PROJECT_MIGRATION_GUIDE.md" -ForegroundColor White
Write-Host "  4. Run setup scripts on the new machine" -ForegroundColor White

Write-Host "`nPress any key to open ZIP location..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

# Open folder containing ZIP
explorer.exe (Split-Path $zipPath -Parent)

Write-Host "`n✓ Done!`n" -ForegroundColor Green
