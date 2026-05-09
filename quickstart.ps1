#!/bin/bash
# Quick Start Script for Windows (PowerShell)
# Football Predictions Pro

Write-Host "================================" -ForegroundColor Cyan
Write-Host "Football Predictions Pro" -ForegroundColor Green
Write-Host "Quick Start Setup" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Activate virtual environment
Write-Host "`n[1/5] Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Install dependencies
Write-Host "`n[2/5] Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt

# Run migrations
Write-Host "`n[3/5] Running migrations..." -ForegroundColor Yellow
python manage.py makemigrations
python manage.py migrate

# Create superuser
Write-Host "`n[4/5] Creating superuser..." -ForegroundColor Yellow
Write-Host "You will be prompted to create an admin account" -ForegroundColor White
python manage.py createsuperuser

# Start server
Write-Host "`n[5/5] Starting development server..." -ForegroundColor Yellow
Write-Host "`n========================================" -ForegroundColor Green
Write-Host "Server running at: http://localhost:8000" -ForegroundColor Green
Write-Host "Admin panel at: http://localhost:8000/admin" -ForegroundColor Green
Write-Host "Press Ctrl+C to stop" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

python manage.py runserver

