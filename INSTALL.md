# Installation and Setup Guide

## Prerequisites

Before installing, ensure you have:
- Python 3.7 or higher
- pip (Python package manager)
- Git (optional, for cloning)
- Admin/sudo access for some installations

## Installation Steps

### 1. Install System Dependencies

#### For Raspberry Pi (Raspbian/Ubuntu):
```bash
# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install build tools
sudo apt-get install -y python3-pip python3-dev
sudo apt-get install -y cmake build-essential
sudo apt-get install -y pkg-config

# Install OpenCV dependencies
sudo apt-get install -y libopencv-dev python3-opencv
sudo apt-get install -y libatlas-base-dev gfortran libjpeg-dev libtiff5-dev libpng-dev
sudo apt-get install -y libavcodec-dev libavformat-dev libswscale-dev libv4l-dev
sudo apt-get install -y libxvidcore-dev libx264-dev

# Install dlib dependencies
sudo apt-get install -y libboost-all-dev
```

#### For Windows:
```powershell
# Install Python from python.org (if not already installed)
# Install Visual C++ Build Tools from Microsoft
# Or install Visual Studio Community Edition

# CMake is needed for dlib
# Download from: https://cmake.org/download/
```

#### For macOS:
```bash
# Install Homebrew (if not already installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install cmake
brew install opencv
```

### 2. Install Python Dependencies

```bash
# Navigate to project directory
cd "IOT based face detection sysytem"

# Upgrade pip
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

**Note:** Installing `face-recognition` and `dlib` may take 15-30 minutes, especially on Raspberry Pi.

### 3. For Raspberry Pi Only

If using Raspberry Pi Camera:
```bash
# Enable camera interface
sudo raspi-config
# Navigate to: Interface Options > Camera > Enable

# Install Pi Camera library
pip install picamera

# Reboot
sudo reboot
```

If using GPIO controls:
```bash
# Install GPIO library
pip install RPi.GPIO
```

### 4. Configure the System

Edit `config/config.yaml` to match your setup:

```yaml
# For USB webcam
camera:
  device_id: 0  # Usually 0 for first webcam

# For Pi Camera
camera:
  device_id: 'pi'

# Adjust GPIO pins to match your wiring
gpio:
  enabled: true  # Set to false if not using GPIO
  pins:
    lock: 17
    led_green: 27
    led_red: 22
    buzzer: 23
```

### 5. Test Installation

```bash
# Run test suite
python test_system.py
```

This will test:
- Module imports
- Configuration loading
- Camera functionality
- Database operations
- Face detection

### 6. Verify Hardware (Raspberry Pi)

If using GPIO devices:
```bash
# Check GPIO status
gpio readall

# Test camera
raspistill -o test.jpg
```

## Troubleshooting

### Issue: dlib installation fails

**Solution for Raspberry Pi:**
```bash
# Increase swap size
sudo nano /etc/dphys-swapfile
# Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=2048

sudo systemctl restart dphys-swapfile

# Install with verbose output
pip install dlib --verbose
```

**Solution for Windows:**
```powershell
# Install pre-built wheel
pip install cmake
pip install dlib-19.22.0-cp39-cp39-win_amd64.whl
```

### Issue: face_recognition installation fails

```bash
# Install dlib first
pip install dlib

# Then install face_recognition
pip install face-recognition
```

### Issue: OpenCV import error

```bash
# Uninstall conflicting packages
pip uninstall opencv-python opencv-contrib-python

# Reinstall
pip install opencv-python
```

### Issue: Camera not detected

1. Check cable connections
2. Enable camera in `raspi-config` (Pi only)
3. Update firmware: `sudo rpi-update`
4. Test with: `ls -l /dev/video*`

### Issue: Permission denied for GPIO

```bash
# Add user to gpio group
sudo usermod -a -G gpio $USER

# Logout and login again
```

## Performance Optimization

### For Raspberry Pi:

1. **Use smaller resolution:**
```yaml
camera:
  resolution:
    width: 320
    height: 240
```

2. **Increase detection interval:**
```yaml
face_detection:
  detection_interval: 3  # Process every 3rd frame
```

3. **Use HOG instead of CNN:**
```yaml
face_detection:
  method: 'hog'  # Faster than 'cnn'
```

4. **Overclock (optional, may void warranty):**
```bash
sudo nano /boot/config.txt
# Add:
# over_voltage=2
# arm_freq=1750
```

## Next Steps

After successful installation:

1. **Register first user:**
```bash
python src/main.py --mode register --name "John Doe"
```

2. **Test detection:**
```bash
python src/main.py --mode detection
```

3. **View logs:**
```bash
python src/main.py --mode logs
```

## Getting Help

- Check `WORKFLOW.md` for detailed system workflow
- Check `QUICKSTART.md` for quick reference
- Review logs in `logs/system.log`
- Check GitHub issues (if repository available)

## Security Recommendations

1. Change default admin password in config
2. Enable database encryption
3. Use HTTPS for cloud communication
4. Regular security updates:
```bash
sudo apt-get update && sudo apt-get upgrade
pip install --upgrade -r requirements.txt
```

---

**Installation complete!** Your IoT Face Detection System is ready to use.
