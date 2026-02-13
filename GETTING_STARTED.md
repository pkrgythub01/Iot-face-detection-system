# Getting Started with IoT Face Detection System

## 🚀 Quick Start Guide

Welcome! This guide will help you get your IoT Face Detection System up and running in minutes.

## 📋 Prerequisites

Before you begin, ensure you have:
- ✅ Windows/Linux/Raspberry Pi OS
- ✅ Python 3.7 or higher
- ✅ A camera (USB webcam or Pi Camera)
- ✅ 4GB RAM minimum (8GB recommended)
- ✅ Internet connection for initial setup

## 🔧 Installation

### Option 1: Automated Setup (Recommended)

#### Windows (PowerShell):
```powershell
cd "IOT based face detection sysytem"
.\setup.ps1
```

#### Linux/Raspberry Pi (Bash):
```bash
cd "IOT based face detection sysytem"
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

1. **Install Dependencies:**
```bash
pip install -r requirements.txt
```

2. **Create Required Directories:**
```bash
mkdir -p data/faces logs models
```

3. **Configure System:**
Edit `config/config.yaml` to match your hardware setup.

## ✅ Verify Installation

Run the test suite:
```bash
python test_system.py
```

This will verify:
- ✓ All required libraries are installed
- ✓ Configuration is valid
- ✓ Camera is working
- ✓ Database operations work
- ✓ Face detection is functional

## 👤 Register Your First User

```bash
python src/main.py --mode register --name "John Doe"
```

Follow the on-screen instructions:
1. Position yourself in front of the camera
2. The system will capture 5 photos automatically
3. Wait for confirmation

## 🎯 Start Face Detection

```bash
python src/main.py --mode detection
```

The system will:
- Continuously monitor for faces
- Recognize registered users
- Grant/deny access automatically
- Log all events

**Press 'q' to quit**

## 📊 View System Information

### List All Users
```bash
python src/main.py --mode list
```

### View Access Logs
```bash
# View last 50 logs
python src/main.py --mode logs

# View logs for specific date
python src/main.py --mode logs --date 2025-10-13

# View more entries
python src/main.py --mode logs --limit 100
```

## ⚙️ Configuration

Edit `config/config.yaml` to customize:

### Camera Settings
```yaml
camera:
  device_id: 0  # USB webcam (0, 1, 2...) or 'pi' for Pi Camera
  resolution:
    width: 640
    height: 480
  fps: 15
```

### Recognition Threshold
```yaml
face_recognition:
  tolerance: 0.6  # Lower = stricter (0.4-0.7)
```

### GPIO Pins (Raspberry Pi)
```yaml
gpio:
  enabled: true
  pins:
    lock: 17        # Electromagnetic lock
    led_green: 27   # Success indicator
    led_red: 22     # Failure indicator
    buzzer: 23      # Alert buzzer
```

## 🔌 Hardware Connections (Raspberry Pi)

### GPIO Pin Layout
```
┌─────────────────────┐
│  Raspberry Pi GPIO  │
├─────────────────────┤
│ Pin 17 → Lock       │
│ Pin 27 → Green LED  │
│ Pin 22 → Red LED    │
│ Pin 23 → Buzzer     │
│ GND    → Ground     │
└─────────────────────┘
```

### Wiring Diagram
```
Lock: GPIO 17 → Relay Module → Electromagnetic Lock → Power Supply
LED: GPIO 27 → 220Ω Resistor → Green LED → GND
LED: GPIO 22 → 220Ω Resistor → Red LED → GND
Buzzer: GPIO 23 → Active Buzzer → GND
```

## 📱 Common Operations

### Add Multiple Users
```bash
python src/main.py --mode register --name "Alice"
python src/main.py --mode register --name "Bob"
python src/main.py --mode register --name "Charlie"
```

### Check System Status
```bash
# View recent logs
python src/main.py --mode logs --limit 10

# Check registered users
python src/main.py --mode list
```

### Test Hardware (Raspberry Pi)
```python
python3 -c "from src.iot_controller import IoTController; from src.utils.config_loader import load_config; controller = IoTController(load_config('config/config.yaml')['gpio']); controller.test_devices()"
```

## 🐛 Troubleshooting

### Camera Not Working
```bash
# Check available cameras
ls -l /dev/video*  # Linux
Get-PnpDevice -Class Camera  # Windows

# Test camera
python test_system.py
```

### Face Not Detected
- Ensure good lighting
- Position face 1-2 feet from camera
- Look directly at camera
- Remove glasses/masks if possible

### Recognition Not Accurate
Adjust tolerance in config:
```yaml
face_recognition:
  tolerance: 0.55  # Lower = stricter
```

### Performance Issues
Optimize settings:
```yaml
camera:
  resolution:
    width: 320    # Lower resolution
    height: 240

face_detection:
  detection_interval: 3  # Process every 3rd frame
  scale_factor: 0.5      # Reduce processing size
```

## 📖 Documentation

- **WORKFLOW.md** - Detailed system workflow
- **ARCHITECTURE.md** - System architecture diagrams
- **PROJECT_PLAN.md** - 10-week project plan
- **QUICKSTART.md** - Quick reference guide
- **INSTALL.md** - Detailed installation guide

## 🔒 Security Best Practices

1. **Change Default Settings:**
```yaml
security:
  admin_password: "your-secure-password"
  encryption_key: "generate-random-key"
```

2. **Enable Database Encryption:**
```yaml
security:
  encrypt_database: true
```

3. **Use HTTPS for Cloud:**
```yaml
security:
  https_only: true
```

4. **Regular Backups:**
```bash
# Database is automatically backed up if configured
# Manual backup:
cp data/database.db backups/database_$(date +%Y%m%d).db
```

## 🌐 Cloud Integration (Optional)

### Enable MQTT
```yaml
mqtt:
  enabled: true
  broker: "your-mqtt-broker.com"
  port: 1883
  username: "your-username"
  password: "your-password"
```

### Enable Email Notifications
```yaml
notifications:
  email:
    enabled: true
    smtp_server: "smtp.gmail.com"
    smtp_port: 587
    sender_email: "your-email@gmail.com"
    sender_password: "your-app-password"
```

## 🎓 Learning Resources

### Understanding Face Recognition
1. Face Detection: Locating faces in images
2. Face Encoding: Converting faces to 128-D vectors
3. Face Recognition: Comparing encodings for matches

### Key Concepts
- **Tolerance**: Lower = stricter matching (0.4-0.7)
- **Confidence**: Match confidence (0.0-1.0)
- **Encodings**: Numerical representation of face features
- **HOG vs CNN**: HOG is faster, CNN is more accurate

## 💡 Tips for Best Results

### Registration
- ✅ Capture in good lighting
- ✅ Face camera directly
- ✅ Use neutral expression
- ✅ Multiple angles helpful
- ❌ Avoid backlighting
- ❌ Don't wear sunglasses

### Detection
- ✅ Consistent lighting
- ✅ Face centered in frame
- ✅ 1-2 feet from camera
- ✅ Look at camera
- ❌ Avoid shadows on face
- ❌ Multiple faces confuse system

## 🚀 Next Steps

1. ✅ Complete installation
2. ✅ Register yourself
3. ✅ Test detection
4. ⬜ Register family/team members
5. ⬜ Configure notifications
6. ⬜ Set up cloud sync
7. ⬜ Install at deployment location
8. ⬜ Monitor and optimize

## 📞 Support

For help:
1. Check documentation files
2. Review `logs/system.log`
3. Run `python test_system.py`
4. Check troubleshooting section
5. Review GitHub issues (if available)

## 🎉 Success!

Your IoT Face Detection System is now ready to use!

**Happy detecting! 🎥👤✨**
