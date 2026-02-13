#!/bin/bash
# Quick Setup Script for Linux/Raspberry Pi
# Run this to set up the environment

echo ""
echo "============================================"
echo "IoT Face Detection System - Quick Setup"
echo "============================================"
echo ""

# Check Python version
echo "Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    echo "✓ Python $PYTHON_VERSION detected"
else
    echo "✗ Python 3 is not installed"
    exit 1
fi

# Check pip
echo ""
echo "Checking pip..."
if command -v pip3 &> /dev/null; then
    echo "✓ pip3 is available"
else
    echo "✗ pip3 is not available"
    echo "Installing pip..."
    sudo apt-get install -y python3-pip
fi

# Update system (Raspberry Pi/Debian/Ubuntu)
echo ""
read -p "Do you want to update system packages? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Updating system..."
    sudo apt-get update
    sudo apt-get upgrade -y
    echo "✓ System updated"
fi

# Install system dependencies
echo ""
echo "============================================"
echo "Installing System Dependencies"
echo "============================================"
echo ""

echo "Installing build tools..."
sudo apt-get install -y python3-pip python3-dev cmake build-essential pkg-config

echo "Installing OpenCV dependencies..."
sudo apt-get install -y libopencv-dev python3-opencv
sudo apt-get install -y libatlas-base-dev gfortran
sudo apt-get install -y libjpeg-dev libtiff5-dev libpng-dev
sudo apt-get install -y libavcodec-dev libavformat-dev libswscale-dev libv4l-dev
sudo apt-get install -y libxvidcore-dev libx264-dev

echo "Installing dlib dependencies..."
sudo apt-get install -y libboost-all-dev

echo "✓ System dependencies installed"

# Create virtual environment (optional)
echo ""
read -p "Do you want to create a virtual environment? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    echo "✓ Virtual environment activated"
fi

# Upgrade pip
echo ""
echo "Upgrading pip..."
python3 -m pip install --upgrade pip
echo "✓ pip upgraded"

# Install Python dependencies
echo ""
echo "============================================"
echo "Installing Python Dependencies"
echo "============================================"
echo ""

echo "Installing basic packages..."
pip3 install numpy pillow pyyaml

echo "Installing OpenCV..."
pip3 install opencv-python

echo "Installing CMake..."
pip3 install cmake

echo "Installing dlib (this may take 20-30 minutes on Raspberry Pi)..."
echo "Please be patient..."
pip3 install dlib

if [ $? -eq 0 ]; then
    echo "✓ dlib installed successfully"
else
    echo "⚠ dlib installation failed"
    echo "You may need to increase swap size on Raspberry Pi"
fi

echo "Installing face_recognition..."
pip3 install face-recognition

echo "Installing remaining dependencies..."
pip3 install -r requirements.txt

echo "✓ All dependencies installed"

# Install optional Raspberry Pi packages
if [ -f /proc/device-tree/model ] && grep -q "Raspberry Pi" /proc/device-tree/model; then
    echo ""
    read -p "Install Raspberry Pi specific packages? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Installing Pi Camera support..."
        pip3 install picamera
        
        echo "Installing GPIO support..."
        pip3 install RPi.GPIO
        
        echo "✓ Raspberry Pi packages installed"
        
        echo ""
        echo "Don't forget to enable the camera interface:"
        echo "  sudo raspi-config"
        echo "  Interface Options > Camera > Enable"
    fi
fi

# Create necessary directories
echo ""
echo "============================================"
echo "Creating Directories"
echo "============================================"
echo ""

mkdir -p data/faces logs models
echo "✓ Directories created"

# Test installation
echo ""
echo "============================================"
echo "Testing Installation"
echo "============================================"
echo ""

python3 test_system.py

# Summary
echo ""
echo "============================================"
echo "Setup Complete!"
echo "============================================"
echo ""
echo "Next steps:"
echo "1. Review and edit config/config.yaml for your setup"
echo "2. Register a user: python3 src/main.py --mode register --name 'Your Name'"
echo "3. Start detection: python3 src/main.py --mode detection"
echo ""
