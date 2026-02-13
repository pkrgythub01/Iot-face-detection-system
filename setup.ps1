# Quick Setup Script for Windows
# Run this in PowerShell to set up the environment

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "IoT Face Detection System - Quick Setup" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($pythonVersion -match "Python 3\.([7-9]|1[0-9])") {
    Write-Host "✓ $pythonVersion detected" -ForegroundColor Green
} else {
    Write-Host "✗ Python 3.7+ is required. Please install Python from python.org" -ForegroundColor Red
    exit 1
}

# Check pip
Write-Host "`nChecking pip..." -ForegroundColor Yellow
$pipVersion = python -m pip --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ pip is available" -ForegroundColor Green
} else {
    Write-Host "✗ pip is not available" -ForegroundColor Red
    exit 1
}

# Upgrade pip
Write-Host "`nUpgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✓ pip upgraded" -ForegroundColor Green

# Create virtual environment (optional but recommended)
$response = Read-Host "`nDo you want to create a virtual environment? (y/n)"
if ($response -eq 'y' -or $response -eq 'Y') {
    Write-Host "`nCreating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
    
    Write-Host "`nActivating virtual environment..." -ForegroundColor Yellow
    .\venv\Scripts\Activate.ps1
    Write-Host "✓ Virtual environment activated" -ForegroundColor Green
}

# Install basic dependencies first
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Installing Dependencies" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "Installing basic packages..." -ForegroundColor Yellow
python -m pip install numpy pillow pyyaml --quiet
Write-Host "✓ Basic packages installed" -ForegroundColor Green

Write-Host "`nInstalling OpenCV..." -ForegroundColor Yellow
python -m pip install opencv-python --quiet
Write-Host "✓ OpenCV installed" -ForegroundColor Green

Write-Host "`nInstalling CMake (required for dlib)..." -ForegroundColor Yellow
python -m pip install cmake --quiet
Write-Host "✓ CMake installed" -ForegroundColor Green

Write-Host "`nInstalling dlib (this may take 10-15 minutes)..." -ForegroundColor Yellow
Write-Host "Please be patient..." -ForegroundColor Yellow
python -m pip install dlib
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ dlib installed successfully" -ForegroundColor Green
} else {
    Write-Host "⚠ dlib installation failed. You may need Visual C++ Build Tools" -ForegroundColor Red
    Write-Host "Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/" -ForegroundColor Yellow
}

Write-Host "`nInstalling face_recognition..." -ForegroundColor Yellow
python -m pip install face-recognition
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ face_recognition installed successfully" -ForegroundColor Green
} else {
    Write-Host "⚠ face_recognition installation failed" -ForegroundColor Red
}

Write-Host "`nInstalling remaining dependencies..." -ForegroundColor Yellow
python -m pip install -r requirements.txt --quiet
Write-Host "✓ All dependencies installed" -ForegroundColor Green

# Create necessary directories
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Creating Directories" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

$directories = @("data", "data/faces", "logs", "models")
foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
        Write-Host "✓ Created $dir" -ForegroundColor Green
    } else {
        Write-Host "✓ $dir already exists" -ForegroundColor Gray
    }
}

# Test installation
Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Testing Installation" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "Running tests..." -ForegroundColor Yellow
python test_system.py

Write-Host "`n============================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Review and edit config/config.yaml for your setup" -ForegroundColor White
Write-Host "2. Register a user: python src/main.py --mode register --name 'Your Name'" -ForegroundColor White
Write-Host "3. Start detection: python src/main.py --mode detection" -ForegroundColor White
Write-Host ""
