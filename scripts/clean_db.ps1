# PowerShell script to clean the FAQ database
Write-Host "🧹 Starting database cleanup..." -ForegroundColor Yellow

# Activate virtual environment if it exists
if (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "🔧 Activating virtual environment..." -ForegroundColor Blue
    & "venv\Scripts\Activate.ps1"
}

# Run the cleanup script
Write-Host "🚀 Running database cleanup script..." -ForegroundColor Green
python scripts/clean_db.py

Write-Host "✨ Database cleanup completed!" -ForegroundColor Green
Write-Host "📝 You can now regenerate FAQs with the new model" -ForegroundColor Cyan


