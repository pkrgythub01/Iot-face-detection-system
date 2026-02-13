#!/usr/bin/env python3
"""
Test/Demo Script
Quick test of system components
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if all required modules can be imported"""
    print("\n" + "="*60)
    print("TESTING MODULE IMPORTS")
    print("="*60 + "\n")
    
    modules_to_test = [
        ('yaml', 'PyYAML'),
        ('cv2', 'opencv-python'),
        ('numpy', 'numpy'),
        ('face_recognition', 'face-recognition'),
    ]
    
    all_ok = True
    
    for module_name, package_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {package_name:20s} - OK")
        except ImportError:
            print(f"✗ {package_name:20s} - NOT INSTALLED")
            all_ok = False
    
    # Test optional modules
    print("\nOptional modules:")
    
    optional_modules = [
        ('picamera', 'picamera (for Pi Camera)'),
        ('RPi.GPIO', 'RPi.GPIO (for GPIO control)'),
    ]
    
    for module_name, package_name in optional_modules:
        try:
            __import__(module_name)
            print(f"✓ {package_name:30s} - OK")
        except ImportError:
            print(f"⚠ {package_name:30s} - Not installed (optional)")
    
    print("\n" + "="*60)
    
    if not all_ok:
        print("\n⚠ Some required packages are missing.")
        print("Install them with: pip install -r requirements.txt\n")
        return False
    else:
        print("\n✓ All required packages are installed!\n")
        return True


def test_configuration():
    """Test configuration loading"""
    print("\n" + "="*60)
    print("TESTING CONFIGURATION")
    print("="*60 + "\n")
    
    try:
        from utils.config_loader import load_config
        config = load_config('config/config.yaml')
        print("✓ Configuration loaded successfully")
        
        # Check key sections
        sections = ['camera', 'face_detection', 'face_recognition', 'database', 'gpio']
        for section in sections:
            if section in config:
                print(f"  ✓ Section '{section}' found")
            else:
                print(f"  ✗ Section '{section}' missing")
        
        return True
    
    except Exception as e:
        print(f"✗ Configuration test failed: {e}")
        return False


def test_camera():
    """Test camera initialization"""
    print("\n" + "="*60)
    print("TESTING CAMERA")
    print("="*60 + "\n")
    
    try:
        from camera import Camera
        from utils.config_loader import load_config
        
        config = load_config('config/config.yaml')
        camera = Camera(config['camera'])
        
        print("Attempting to capture a frame...")
        frame = camera.capture_frame()
        
        if frame is not None:
            print(f"✓ Frame captured successfully! Shape: {frame.shape}")
            
            # Save test image
            import cv2
            test_image_path = "data/test_capture.jpg"
            os.makedirs(os.path.dirname(test_image_path), exist_ok=True)
            cv2.imwrite(test_image_path, frame)
            print(f"✓ Test image saved to {test_image_path}")
            
            camera.release()
            return True
        else:
            print("✗ Failed to capture frame")
            camera.release()
            return False
    
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False


def test_database():
    """Test database operations"""
    print("\n" + "="*60)
    print("TESTING DATABASE")
    print("="*60 + "\n")
    
    try:
        from database import Database
        import numpy as np
        
        config = {
            'type': 'sqlite',
            'path': 'data/test_database.db'
        }
        
        db = Database(config)
        print("✓ Database initialized")
        
        # Test adding a user
        encodings = [np.random.rand(128) for _ in range(2)]
        user_id = db.add_user('Test User', encodings)
        print(f"✓ User added with ID: {user_id}")
        
        # Test retrieving user
        user = db.get_user(user_id)
        print(f"✓ User retrieved: {user['name']}")
        
        # Test logging access
        db.log_access(user_id, 'granted', 0.95)
        print("✓ Access log created")
        
        db.close()
        return True
    
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False


def test_face_detection():
    """Test face detection"""
    print("\n" + "="*60)
    print("TESTING FACE DETECTION")
    print("="*60 + "\n")
    
    try:
        import cv2
        from face_detection import FaceDetector
        
        # Load test image
        test_image_path = "data/test_capture.jpg"
        if not os.path.exists(test_image_path):
            print("⚠ No test image available. Run camera test first.")
            return False
        
        frame = cv2.imread(test_image_path)
        print("✓ Test image loaded")
        
        config = {
            'method': 'hog',
            'scale_factor': 0.5,
            'min_face_size': 50
        }
        
        detector = FaceDetector(config)
        print("✓ Face detector initialized")
        
        face_locations = detector.detect_faces(frame)
        print(f"✓ Detection complete. Found {len(face_locations)} face(s)")
        
        if len(face_locations) > 0:
            # Draw faces
            output_frame = detector.draw_faces(frame, face_locations)
            output_path = "data/test_detection.jpg"
            cv2.imwrite(output_path, output_frame)
            print(f"✓ Detection result saved to {output_path}")
        
        return True
    
    except Exception as e:
        print(f"✗ Face detection test failed: {e}")
        return False


def main():
    """Main test function"""
    print("\n" + "="*60)
    print("IOT FACE DETECTION SYSTEM - TEST SUITE")
    print("="*60)
    
    tests = [
        ("Module Imports", test_imports),
        ("Configuration", test_configuration),
        ("Database", test_database),
        ("Camera", test_camera),
        ("Face Detection", test_face_detection),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except KeyboardInterrupt:
            print("\n\nTests interrupted by user")
            break
        except Exception as e:
            print(f"\n✗ Unexpected error in {test_name}: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{test_name:20s} - {status}")
    
    print(f"\n{passed}/{total} tests passed")
    print("="*60 + "\n")
    
    if passed == total:
        print("✓ All tests passed! System is ready to use.")
        print("\nNext steps:")
        print("  1. Register users: python src/main.py --mode register --name 'Your Name'")
        print("  2. Start detection: python src/main.py --mode detection")
    else:
        print("⚠ Some tests failed. Please fix the issues before proceeding.")


if __name__ == "__main__":
    main()
