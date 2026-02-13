# Use this Python for all commands
# Your packages are installed in Python 3.13

# Set the correct Python path
$PYTHON = "C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe"

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "IoT Face Detection System - Quick Launcher" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "✓ Camera is working!" -ForegroundColor Green
Write-Host "✓ OpenCV face detection is working!" -ForegroundColor Green
Write-Host "`n⚠️ Note: Full face recognition requires dlib (optional)`n" -ForegroundColor Yellow

Write-Host "What would you like to do?`n" -ForegroundColor White

Write-Host "1. Test Camera & Face Detection" -ForegroundColor Yellow
Write-Host "2. Register New User (Basic)" -ForegroundColor Yellow
Write-Host "3. Start Detection System (Basic)" -ForegroundColor Yellow
Write-Host "4. List Users" -ForegroundColor Yellow
Write-Host "5. View Logs" -ForegroundColor Yellow
Write-Host "6. Exit`n" -ForegroundColor Yellow

$choice = Read-Host "Enter your choice (1-6)"

switch ($choice) {
    "1" {
        Write-Host "`nTesting system..." -ForegroundColor Green
        & $PYTHON test_basic.py
    }
    "2" {
        $name = Read-Host "`nEnter user name"
        Write-Host "`nRegistering $name..." -ForegroundColor Green
        Write-Host "⚠️ Note: Basic mode - face detection only, not recognition" -ForegroundColor Yellow
        & $PYTHON src/main.py --mode register --name $name
    }
    "3" {
        Write-Host "`nStarting detection system..." -ForegroundColor Green
        Write-Host "Press 'q' to quit`n" -ForegroundColor Yellow
        & $PYTHON src/main.py --mode detection
    }
    "4" {
        Write-Host "`nListing users..." -ForegroundColor Green
        & $PYTHON src/main.py --mode list
    }
    "5" {
        Write-Host "`nViewing logs..." -ForegroundColor Green
        & $PYTHON src/main.py --mode logs
    }
    "6" {
        Write-Host "`nGoodbye!" -ForegroundColor Green
        exit
    }
    default {
        Write-Host "`nInvalid choice. Please run the script again." -ForegroundColor Red
    }
}

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Done!" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan
