# Quick Start Guide - IoT Face Detection System

## Prerequisites Checklist
- [ ] Raspberry Pi 4 or ESP32-CAM
- [ ] Camera module (Pi Camera v2 or USB webcam)
- [ ] MicroSD card (32GB minimum)
- [ ] Power supply (5V 3A)
- [ ] Monitor, keyboard, mouse (for initial setup)
- [ ] Internet connection (WiFi or Ethernet)

---

## Step-by-Step Setup

### 1. Prepare Raspberry Pi (30 minutes)

**1.1 Flash OS**
```powershell
# Download Raspberry Pi Imager from:
# https://www.raspberrypi.org/software/

# Flash Raspbian OS to SD card using the imager
# Enable SSH and WiFi during imaging process
```

**1.2 First Boot**
- Insert SD card into Raspberry Pi
- Connect power, monitor, keyboard, mouse
- Wait for boot (2-3 minutes)
- Complete initial setup wizard

**1.3 Update System**
```bash
sudo apt-get update
sudo apt-get upgrade -y
sudo reboot
```

---

### 2. Install Dependencies (45 minutes)

**2.1 Install System Packages**
```bash
# Essential packages
sudo apt-get install -y python3-pip python3-dev
sudo apt-get install -y cmake build-essential
sudo apt-get install -y libopencv-dev python3-opencv
sudo apt-get install -y libatlas-base-dev gfortran
```

**2.2 Install Python Libraries**
```bash
# Upgrade pip
pip3 install --upgrade pip

# Install core libraries
pip3 install numpy
pip3 install opencv-python
pip3 install imutils
pip3 install Pillow

# Install face recognition (this may take 20-30 minutes)
pip3 install face-recognition
pip3 install dlib

# Install IoT libraries
pip3 install paho-mqtt
pip3 install requests

# Install utilities
pip3 install PyYAML
```

---

### 3. Setup Camera (15 minutes)

**3.1 Enable Camera Interface**
```bash
sudo raspi-config
# Navigate to: Interface Options > Camera > Enable
# Reboot when prompted
```

**3.2 Test Camera**
```bash
# For Pi Camera
raspistill -o test.jpg
# Check if test.jpg was created

# For USB Webcam
ls -l /dev/video*
# Should show /dev/video0
```

**3.3 Test with Python**
```python
# Create test_camera.py
import cv2

# For USB camera (0) or Pi camera
cap = cv2.VideoCapture(0)

if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        cv2.imwrite('camera_test.jpg', frame)
        print("✓ Camera working!")
    else:
        print("✗ Failed to capture frame")
else:
    print("✗ Camera not detected")

cap.release()
```

---

### 4. Clone/Setup Project (10 minutes)

**4.1 Create Project Structure**
```bash
cd ~
mkdir -p "IOT_Face_Detection"
cd "IOT_Face_Detection"

# Create directory structure
mkdir -p config data/faces models logs src tests
```

**4.2 Create Configuration File**
```bash
# Create config/config.yaml
```

---

### 5. First Test Run (15 minutes)

**5.1 Test Face Detection**
```python
# Create test_detection.py
import cv2
import face_recognition

# Load test image
image = face_recognition.load_image_file("test.jpg")

# Detect faces
face_locations = face_recognition.face_locations(image)

print(f"Found {len(face_locations)} face(s)")
```

**5.2 Run Simple Detection**
```bash
python3 test_detection.py
```

---

## Quick Commands Reference

### System Commands
```bash
# Check system status
vcgencmd measure_temp          # Check temperature
free -h                         # Check memory
df -h                           # Check disk space

# Network
ifconfig                        # Check IP address
ping google.com                 # Test internet

# Service management
sudo systemctl start face_detection
sudo systemctl stop face_detection
sudo systemctl status face_detection
```

### Python Commands
```bash
# Run main application
python3 src/main.py

# Register new user
python3 src/main.py --register --name "John Doe"

# Start detection
python3 src/main.py --mode detection

# View logs
python3 src/main.py --logs
```

### GPIO Control (for peripherals)
```python
import RPi.GPIO as GPIO

# Setup
GPIO.setmode(GPIO.BCM)
GPIO.setup(17, GPIO.OUT)  # LED/Lock pin

# Control
GPIO.output(17, GPIO.HIGH)  # ON
GPIO.output(17, GPIO.LOW)   # OFF

# Cleanup
GPIO.cleanup()
```

---

## Troubleshooting Common Issues

### Issue: Camera not detected
```bash
# Solution 1: Check cable connection
# Solution 2: Enable camera in raspi-config
sudo raspi-config

# Solution 3: Update firmware
sudo rpi-update
```

### Issue: face_recognition installation fails
```bash
# Solution: Install dependencies first
sudo apt-get install -y cmake
sudo apt-get install -y libatlas-base-dev
pip3 install dlib --verbose
```

### Issue: Low memory warning
```bash
# Solution: Increase swap size
sudo nano /etc/dphys-swapfile
# Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=1024
sudo systemctl restart dphys-swapfile
```

### Issue: Slow detection
- Reduce image resolution
- Use smaller models
- Add GPU acceleration
- Implement frame skipping

---

## Performance Tips

1. **Optimize Image Size**
   - Use 320x240 or 640x480 resolution
   - Don't process full HD unnecessarily

2. **Use Frame Skipping**
   - Process every 2nd or 3rd frame
   - Reduces CPU load by 50-66%

3. **Enable Hardware Acceleration**
   - Use Raspberry Pi's GPU
   - Consider Coral USB Accelerator

4. **Reduce Recognition Frequency**
   - Only recognize when face detected
   - Cache recent recognitions

---

## Next Steps

1. ✅ Complete hardware setup
2. ✅ Install all dependencies
3. ✅ Test camera functionality
4. ⬜ Register your first user
5. ⬜ Test face recognition
6. ⬜ Configure IoT peripherals
7. ⬜ Set up notifications
8. ⬜ Deploy to production

---

## Support Resources

- **Documentation:** See WORKFLOW.md
- **Project Plan:** See PROJECT_PLAN.md
- **Issues:** Create issue in repository
- **Community:** Raspberry Pi Forums, OpenCV Forums

---

**Last Updated:** October 13, 2025
