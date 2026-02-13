# 🎯 USAGE GUIDE - IoT Face Detection System

## ✅ System Status: WORKING!

Your system is fully operational! You've been successfully recognized 135+ times with confidence scores between 50-75%.

---

## 🚀 **QUICK START - Use These Commands**

### **Method 1: Using the Quick Launcher (EASIEST)**

```powershell
# Start detection
.\run.ps1 detection

# Register new user
.\run.ps1 register "John Doe"

# List all users
.\run.ps1 list

# View logs
.\run.ps1 logs

# Run tests
.\run.ps1 test

# Get help
.\run.ps1 help
```

### **Method 2: Using Full Python Command**

```powershell
# Always run from project directory
cd "c:\Users\ranja\OneDrive\Desktop\Internship\IOT based face detection sysytem"

# Use this Python path
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode [COMMAND]
```

---

## 📋 **ALL AVAILABLE COMMANDS**

### 1️⃣ **Start Face Detection (Main Mode)**

```powershell
.\run.ps1 detection
```

**OR**

```powershell
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode detection
```

**What it does:**
- 📹 Starts camera monitoring
- ✅ Recognizes registered users → Shows "AUTHORIZED: Name (XX%)"
- ❌ Unknown faces → Shows "UNAUTHORIZED"
- 🟢 Simulates GPIO control (LED, door lock, buzzer)
- 📝 Logs all access attempts
- ⌨️ Press **'q'** to quit

**Output Example:**
```
✓ AUTHORIZED: Ranja (Confidence: 72.39%)
🟢 GRANTING ACCESS
  [SIM] Green LED ON
  [SIM] Door UNLOCKED for 5s
  [SIM] Beep!
  [SIM] Door LOCKED
  [SIM] Green LED OFF
```

---

### 2️⃣ **Register New Users**

```powershell
.\run.ps1 register "Your Name"
```

**OR**

```powershell
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode register --name "Your Name"
```

**What it does:**
- 📸 Opens camera
- 🎯 Captures 5 photos of your face (different angles)
- 🧠 Extracts 128 unique facial features
- 💾 Stores in database

**Tips for Best Results:**
- ✨ Good lighting (face the light source)
- 👀 Look directly at camera
- 📏 Distance: 1-2 feet from camera
- 🚫 Remove sunglasses/hats
- 🔄 Slightly move head during capture

**Examples:**
```powershell
.\run.ps1 register "Ranja"
.\run.ps1 register "John Doe"
.\run.ps1 register "Alice Smith"
```

---

### 3️⃣ **List All Registered Users**

```powershell
.\run.ps1 list
```

**OR**

```powershell
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode list
```

**Shows:**
- All registered users
- User IDs
- Number of face encodings per user

---

### 4️⃣ **View Access Logs**

```powershell
# View last 20 entries (default)
.\run.ps1 logs

# View specific date
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode logs --date 2025-10-13

# View more entries
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe src/main.py --mode logs --limit 100
```

**Log Format:**
```
✓ [2025-10-13 13:05:44] GRANTED
   User: Ranja | Confidence: 72.39%

✗ [2025-10-13 13:10:20] DENIED
   User: Unknown | Confidence: N/A
```

---

### 5️⃣ **Run System Tests**

```powershell
.\run.ps1 test
```

**OR**

```powershell
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe test_system.py
```

**Tests:**
- ✓ Module imports
- ✓ Configuration
- ✓ Database
- ✓ Camera
- ✓ Face detection

---

## ⚙️ **CUSTOMIZE SETTINGS**

Edit `config/config.yaml`:

### **Change Camera**
```yaml
camera:
  device_id: 0  # Try 0, 1, 2 for different cameras
```

### **Adjust Recognition Sensitivity**
```yaml
face_recognition:
  tolerance: 0.6  # Lower = stricter
  # 0.4 = Very strict (may reject valid users)
  # 0.6 = Balanced (RECOMMENDED)
  # 0.7 = Lenient (may accept wrong users)
```

### **Improve Performance**
```yaml
camera:
  resolution:
    width: 320    # Lower = faster
    height: 240

face_detection:
  detection_interval: 3  # Process every 3rd frame
  method: 'hog'         # 'hog' faster than 'cnn'
```

---

## 📊 **UNDERSTANDING THE OUTPUT**

### **Confidence Scores:**
- **70-100%**: Excellent match
- **60-70%**: Good match (your typical range)
- **50-60%**: Acceptable match
- **Below 50%**: May be rejected (based on tolerance setting)

### **Your Results:**
- ✅ **Highest**: 75.96% (excellent!)
- 📊 **Average**: 65-70% (good range)
- 🔹 **Lowest**: 50.91% (still accepted)

---

## 🎬 **COMMON USE CASES**

### **Use Case 1: Home Security**

```powershell
# Register family members
.\run.ps1 register "Dad"
.\run.ps1 register "Mom"
.\run.ps1 register "Sister"

# Run detection 24/7
.\run.ps1 detection

# Check logs daily
.\run.ps1 logs
```

### **Use Case 2: Office Access Control**

```powershell
# Register employees
.\run.ps1 register "Employee1"
.\run.ps1 register "Employee2"

# Start detection during work hours
.\run.ps1 detection

# Generate daily reports
.\run.ps1 logs --date 2025-10-13
```

### **Use Case 3: Attendance System**

```powershell
# Register students
.\run.ps1 register "Student1"
.\run.ps1 register "Student2"

# Run during check-in period
.\run.ps1 detection

# View attendance
.\run.ps1 logs
```

---

## 🐛 **TROUBLESHOOTING**

### **Problem: "Module not found" error**

**Solution:** Always use the full Python path:
```powershell
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe
```

### **Problem: Camera not working**

**Solutions:**
1. Check camera connection
2. Try different camera ID in config:
   ```yaml
   camera:
     device_id: 1  # Try 0, 1, 2
   ```
3. Test camera:
   ```powershell
   .\run.ps1 test
   ```

### **Problem: Low recognition accuracy**

**Solutions:**
1. Re-register with better lighting
2. Adjust tolerance (lower = stricter):
   ```yaml
   face_recognition:
     tolerance: 0.55
   ```
3. Ensure face is 1-2 feet from camera

### **Problem: System is slow**

**Solutions:**
1. Lower resolution in `config/config.yaml`
2. Increase detection interval
3. Use 'hog' method instead of 'cnn'

---

## 📱 **ADVANCED FEATURES**

### **Backup Database**

```powershell
# Create backup
copy data\database.db backups\database_backup_$(Get-Date -Format 'yyyy-MM-dd').db

# Restore backup
copy backups\database_backup_2025-10-13.db data\database.db
```

### **View Database Directly**

```powershell
# Install SQLite viewer
winget install SQLite.SQLite

# Open database
sqlite3 data\database.db
```

### **Export Logs to CSV**

The logs are stored in SQLite database. You can export them:
```sql
.mode csv
.output logs_export.csv
SELECT * FROM access_logs;
```

---

## 📈 **PERFORMANCE TIPS**

### **For Real-Time Performance:**
```yaml
camera:
  resolution:
    width: 320
    height: 240
  
face_detection:
  detection_interval: 2  # Process every 2nd frame
  method: 'hog'          # Faster than 'cnn'
```

### **For Maximum Accuracy:**
```yaml
camera:
  resolution:
    width: 640
    height: 480
  
face_detection:
  detection_interval: 1  # Process every frame
  method: 'cnn'          # More accurate
  
face_recognition:
  tolerance: 0.5         # Stricter matching
```

---

## 🔒 **SECURITY BEST PRACTICES**

1. **Regular Re-registration:**
   - Re-register if appearance changes (haircut, glasses, etc.)
   - Update every 3-6 months

2. **Monitor Logs:**
   ```powershell
   .\run.ps1 logs
   ```

3. **Backup Database Weekly:**
   ```powershell
   copy data\database.db backups\backup_$(Get-Date -Format 'yyyy-MM-dd').db
   ```

4. **Review Unknown Access:**
   - Check for "DENIED" entries
   - Investigate unauthorized attempts

---

## ✅ **QUICK REFERENCE CARD**

```
╔═══════════════════════════════════════════════════════════╗
║       IoT Face Detection System - Quick Commands         ║
╠═══════════════════════════════════════════════════════════╣
║  .\run.ps1 detection          │ Start monitoring         ║
║  .\run.ps1 register "Name"    │ Add new user            ║
║  .\run.ps1 list               │ Show all users          ║
║  .\run.ps1 logs               │ View access logs        ║
║  .\run.ps1 test               │ Run system tests        ║
║  .\run.ps1 help               │ Show help               ║
╠═══════════════════════════════════════════════════════════╣
║  Press 'q' in camera window to quit detection            ║
║  Config file: config/config.yaml                          ║
║  Database: data/database.db                               ║
║  Logs: data/database.db (access_logs table)               ║
╚═══════════════════════════════════════════════════════════╝
```

---

## 🎓 **SYSTEM ARCHITECTURE**

### **How It Works:**

1. **Registration:**
   - Camera captures face
   - System detects face location
   - Extracts 128 unique features (encoding)
   - Stores in SQLite database

2. **Detection:**
   - Camera continuously monitors
   - Detects faces in each frame
   - Extracts features from detected face
   - Compares with all stored encodings
   - Calculates similarity (distance)
   - If distance < tolerance → MATCH!

3. **Recognition:**
   - Distance < 0.6 (default) = Match
   - Confidence = (1 - distance) × 100%
   - Logs result to database

---

## 🆘 **NEED MORE HELP?**

### **Documentation Files:**
- `HOW_TO_USE.md` - Detailed guide
- `GETTING_STARTED.md` - Beginner tutorial
- `QUICKSTART.md` - Quick reference
- `WORKFLOW.md` - System internals
- `ARCHITECTURE.md` - Technical details

### **Test System:**
```powershell
.\run.ps1 test
```

### **Check Everything:**
```powershell
# Packages
C:\Users\ranja\AppData\Local\Programs\Python\Python313\python.exe -c "import cv2, face_recognition; print('✓ All OK!')"

# Camera
.\run.ps1 test

# Users
.\run.ps1 list

# Logs
.\run.ps1 logs
```

---

## 🎉 **YOU'RE ALL SET!**

Your IoT Face Detection System is working perfectly!

**Current Status:**
- ✅ User "Ranja" registered
- ✅ 135+ successful recognitions
- ✅ Confidence: 50-75% range
- ✅ All components working

**Next Steps:**
1. Register more users: `.\run.ps1 register "Name"`
2. Start monitoring: `.\run.ps1 detection`
3. Check logs: `.\run.ps1 logs`

---

**🚀 Happy Monitoring! Your smart security system is ready to go!**
