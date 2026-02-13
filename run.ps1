# Quick launcher script for IoT Face Detection System
# Usage: .\run.ps1 <command> [name]
# Examples:
#   .\run.ps1 detection
#   .\run.ps1 register "John Doe"
#   .\run.ps1 list
#   .\run.ps1 logs
#   .\run.ps1 delete "John Doe"
#   .\run.ps1 test_image "data\faces\sample.jpg"

param(
    [Parameter(Position=0)]
    [string]$Mode = "detection",
    
    [Parameter(Position=1)]
    [string]$Name = ""
    ,
    [Parameter(Position=2)]
    [string]$Image = ""
)

$PYTHON = "C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe"
# Default python path (keep as first option)
$PYTHON = "C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe"

# Determine script directory robustly (works when script is invoked from any CWD)
if ($PSVersionTable.PSVersion.Major -ge 3 -and $PSScriptRoot) {
    $ScriptDir = $PSScriptRoot
} else {
    $ScriptDir = Split-Path -Path $MyInvocation.MyCommand.Definition -Parent
}

# Path to main script
$SCRIPT = Join-Path $ScriptDir "src\main.py"

# Change to script directory
Set-Location -Path $ScriptDir

# If the hard-coded python path doesn't exist, try to find python on PATH
if (-not (Test-Path -Path $PYTHON)) {
    $pyCmd = Get-Command python -ErrorAction SilentlyContinue
    if ($pyCmd) {
        $PYTHON = $pyCmd.Source
    } else {
        Write-Host "❌ Python executable not found. Please install Python or set the correct path in this script." -ForegroundColor Red
        Write-Host "You can also run the script using: powershell -ExecutionPolicy Bypass -File '" + $MyInvocation.MyCommand.Definition + "' <command>" -ForegroundColor Yellow
        exit 1
    }
}

switch ($Mode.ToLower()) {
    "register" {
        if ($Name -eq "") {
            Write-Host "❌ Error: Please provide a name for registration" -ForegroundColor Red
            Write-Host "Usage: .\run.ps1 register 'Your Name'" -ForegroundColor Yellow
            exit 1
        }
        & $PYTHON $SCRIPT --mode register --name $Name
    }
    "detection" {
        Write-Host "🚀 Starting Face Detection System..." -ForegroundColor Green
        Write-Host "Press 'q' in the camera window to quit" -ForegroundColor Yellow
        & $PYTHON $SCRIPT --mode detection
    }
    "list" {
        & $PYTHON $SCRIPT --mode list
    }
    "logs" {
        & $PYTHON $SCRIPT --mode logs
    }
    "delete" {
        if ($Name -eq "") {
            Write-Host "❌ Error: Please provide a name to delete" -ForegroundColor Red
            Write-Host "Usage: .\run.ps1 delete 'User Name'" -ForegroundColor Yellow
            exit 1
        }
        & $PYTHON $SCRIPT --mode delete --name $Name
    }
    "test_image" {
        if ($Image -eq "") {
            Write-Host "❌ Error: Please provide an image path" -ForegroundColor Red
            Write-Host "Usage: .\run.ps1 test_image 'path\\to\\image.jpg'" -ForegroundColor Yellow
            exit 1
        }
        & $PYTHON $SCRIPT --mode test_image --image $Image
    }
    "test" {
        & $PYTHON test_system.py
    }
    "help" {
        Write-Host @"
═══════════════════════════════════════════════
IoT Face Detection System - Quick Launcher
═══════════════════════════════════════════════

USAGE:
  .\run.ps1 <command> [options]

COMMANDS:
  detection          Start face detection (default)
  register "Name"    Register a new user
  list               List all registered users
  logs               View access logs
    delete "Name"      Delete a user and all their data
    test_image "Path"  Test a static image for recognition
  test               Run system tests
  help               Show this help

EXAMPLES:
  .\run.ps1 detection
  .\run.ps1 register "John Doe"
  .\run.ps1 list
  .\run.ps1 logs
    .\run.ps1 delete "John Doe"
    .\run.ps1 test_image "data\\faces\\some_image.jpg"

═══════════════════════════════════════════════
"@ -ForegroundColor Cyan
    }
    default {
        Write-Host "❌ Unknown command: $Mode" -ForegroundColor Red
        Write-Host "Run '.\run.ps1 help' for usage information" -ForegroundColor Yellow
    }
}
