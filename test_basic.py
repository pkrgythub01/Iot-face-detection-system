#!/usr/bin/env python3
"""
Simplified Test System - Works without dlib/face_recognition
Tests basic components only
"""

import sys
import os

def test_imports():
    """Test if basic modules can be imported"""
    print("\n" + "="*60)
    print("TESTING BASIC MODULE IMPORTS")
    print("="*60 + "\n")
    
    modules_to_test = [
        ('yaml', 'PyYAML'),
        ('cv2', 'opencv-python'),
        ('numpy', 'numpy'),
        ('PIL', 'pillow'),
    ]
    
    all_ok = True
    
    for module_name, package_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {package_name:20s} - OK")
        except ImportError:
            print(f"✗ {package_name:20s} - NOT INSTALLED")
            all_ok = False
    
    print("\n" + "="*60)
    
    if not all_ok:
        print("\n⚠ Some required packages are missing.")
        print("Install them with: pip install numpy opencv-python pillow pyyaml\n")
        return False
    else:
        print("\n✓ All basic packages are installed!\n")
        return True


def test_camera():
    """Test camera functionality"""
    print("\n" + "="*60)
    print("TESTING CAMERA")
    print("="*60 + "\n")
    
    try:
        import cv2
        
        print("Attempting to open camera...")
        camera = cv2.VideoCapture(0)
        
        if camera.isOpened():
            print("✓ Camera opened successfully!")
            
            ret, frame = camera.read()
            if ret and frame is not None:
                print(f"✓ Frame captured! Shape: {frame.shape}")
                
                # Save test image
                os.makedirs('data', exist_ok=True)
                cv2.imwrite('data/test_camera.jpg', frame)
                print("✓ Test image saved to data/test_camera.jpg")
                
                camera.release()
                return True
            else:
                print("✗ Failed to capture frame")
                camera.release()
                return False
        else:
            print("✗ Could not open camera")
            print("\nTry these solutions:")
            print("1. Check if camera is connected")
            print("2. Close other apps using camera")
            print("3. Try different camera ID (0, 1, 2)")
            return False
    
    except Exception as e:
        print(f"✗ Camera test failed: {e}")
        return False


def test_face_detection_opencv():
    """Test face detection using OpenCV only (no dlib)"""
    print("\n" + "="*60)
    print("TESTING FACE DETECTION (OpenCV)")
    print("="*60 + "\n")
    
    try:
        import cv2
        
        # Check if test image exists
        if not os.path.exists('data/test_camera.jpg'):
            print("⚠ No test image. Run camera test first.")
            return False
        
        # Load image
        frame = cv2.imread('data/test_camera.jpg')
        print("✓ Test image loaded")
        
        # Load Haar Cascade
        cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        face_cascade = cv2.CascadeClassifier(cascade_path)
        
        if face_cascade.empty():
            print("✗ Failed to load Haar Cascade")
            return False
        
        print("✓ Haar Cascade loaded")
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(50, 50)
        )
        
        print(f"✓ Detection complete. Found {len(faces)} face(s)")
        
        if len(faces) > 0:
            # Draw rectangles
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            cv2.imwrite('data/test_detection.jpg', frame)
            print("✓ Detection result saved to data/test_detection.jpg")
        
        return True
    
    except Exception as e:
        print(f"✗ Face detection test failed: {e}")
        return False


def main():
    """Main test function"""
    print("\n" + "="*60)
    print("SIMPLIFIED SYSTEM TEST")
    print("(Basic functionality without face_recognition)")
    print("="*60)
    
    tests = [
        ("Module Imports", test_imports),
        ("Camera", test_camera),
        ("Face Detection (OpenCV)", test_face_detection_opencv),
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
        print(f"{test_name:30s} - {status}")
    
    print(f"\n{passed}/{total} tests passed")
    print("="*60 + "\n")
    
    if passed == total:
        print("✓ Basic system is working!")
        print("\nNote: This is a simplified version without face_recognition.")
        print("For full features, you need to install dlib and face_recognition.")
        print("\nNext steps:")
        print("  1. Your camera is working!")
        print("  2. Basic face detection works with OpenCV")
        print("  3. For face recognition, see INSTALL.md for dlib installation")
    else:
        print("⚠ Some tests failed. Please fix the issues.")
        
        if results[0][1] == False:  # Imports failed
            print("\nQuick fix:")
            print("  pip install numpy opencv-python pillow pyyaml")


if __name__ == "__main__":
    main()
