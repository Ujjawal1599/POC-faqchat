# Amazon Chatbot FAQ Generator PowerShell Script
# This script runs the FAQ generator and provides a nice interface

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Amazon Chatbot FAQ Generator" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Starting FAQ generation..." -ForegroundColor Yellow
Write-Host ""

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python and try again" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if we're in the right directory
if (-not (Test-Path "generate_sample_faqs_simple.py")) {
    Write-Host "❌ ERROR: FAQ generator script not found" -ForegroundColor Red
    Write-Host "Please run this script from the scripts directory" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ FAQ generator script found" -ForegroundColor Green
Write-Host ""
Write-Host "Running FAQ generator..." -ForegroundColor Yellow
Write-Host ""

# Run the FAQ generator
try {
    python generate_sample_faqs_simple.py
    $exitCode = $LASTEXITCODE
    
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    if ($exitCode -eq 0) {
        Write-Host "  FAQ Generation Complete!" -ForegroundColor Green
    } else {
        Write-Host "  FAQ Generation Completed with Warnings" -ForegroundColor Yellow
    }
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    
} catch {
    Write-Host "❌ ERROR: Failed to run FAQ generator" -ForegroundColor Red
    Write-Host "Error details: $_" -ForegroundColor Red
}

Write-Host "Press Enter to exit..."
Read-Host
