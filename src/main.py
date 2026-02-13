#!/usr/bin/env python3
"""
IoT Face Detection System - Main Application
Entry point for the face detection and recognition system
"""

import argparse
import sys
import os
import time
from datetime import datetime
import yaml

# Add src directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from camera import Camera
from face_detection import FaceDetector
from face_recognition_module import FaceRecognizer
from database import Database
from iot_controller import IoTController
from utils.logger import setup_logger
from utils.config_loader import load_config

class FaceDetectionSystem:
    def delete_user(self, name):
        """Delete a user: remove face images and database records"""
        self.logger.info(f"Deleting user: {name}")
        # Delete face images
        face_dir = "data/faces"
        deleted_images = 0
        for file in os.listdir(face_dir):
            if file.startswith(f"{name}_") and file.endswith(".jpg"):
                try:
                    os.remove(os.path.join(face_dir, file))
                    deleted_images += 1
                except Exception as e:
                    self.logger.error(f"Failed to delete image {file}: {e}")
        if deleted_images:
            print(f"Deleted {deleted_images} face images for {name}.")
        else:
            print(f"No face images found for {name}.")
        # Delete from database
        try:
            self.database.delete_user(name)
            print(f"Deleted database records for {name}.")
            self.logger.info(f"Deleted database records for {name}.")
        except Exception as e:
            print(f"Failed to delete database records for {name}: {e}")
            self.logger.error(f"Failed to delete database records for {name}: {e}")
    """Main system class that orchestrates all components"""
    
    def __init__(self, config_path="config/config.yaml"):
        """Initialize the face detection system"""
        # Load configuration
        self.config = load_config(config_path)
        
        # Setup logger
        self.logger = setup_logger(
            log_file=self.config['logging']['file'],
            log_level=self.config['logging']['level']
        )
        
        self.logger.info("=" * 60)
        self.logger.info("IoT Face Detection System Starting...")
        self.logger.info("=" * 60)
        
        # Initialize components
        try:
            self.camera = Camera(self.config['camera'])
            self.detector = FaceDetector(self.config['face_detection'])
            self.recognizer = FaceRecognizer(self.config['face_recognition'])
            self.database = Database(self.config['database'])
            self.iot_controller = IoTController(self.config['gpio']) if self.config['gpio']['enabled'] else None
            
            self.logger.info("✓ All components initialized successfully")
        except Exception as e:
            self.logger.error(f"✗ Initialization failed: {e}")
            raise
    
    def register_user(self, name):
        """Register a new user by capturing multiple images"""
        self.logger.info(f"Starting registration for user: {name}")
        
        required_images = self.config['registration']['required_images']
        capture_delay = self.config['registration']['capture_delay']
        
        print(f"\n{'='*60}")
        print(f"USER REGISTRATION: {name}")
        print(f"{'='*60}")
        print(f"Please look at the camera. {required_images} photos will be captured.")
        print("Press 'q' to cancel\n")
        
        encodings = []
        captured = 0
        
        while captured < required_images:
            # Capture frame
            frame = self.camera.capture_frame()
            if frame is None:
                self.logger.error("Failed to capture frame")
                continue
            
            # Detect faces
            face_locations = self.detector.detect_faces(frame)
            
            if len(face_locations) == 0:
                print("⚠ No face detected. Please position yourself in front of the camera.")
                time.sleep(0.5)
                continue
            
            if len(face_locations) > 1:
                print("⚠ Multiple faces detected. Please ensure only one person is in frame.")
                time.sleep(0.5)
                continue
            
            # Extract face encoding
            encoding = self.recognizer.extract_encoding(frame, face_locations)
            if encoding is not None and len(encoding) > 0:
                encodings.append(encoding[0])
                captured += 1
                print(f"✓ Captured image {captured}/{required_images}")
                
                # Save image
                if self.config['registration']['store_images']:
                    img_path = f"data/faces/{name}_{captured}_{int(time.time())}.jpg"
                    self.camera.save_frame(frame, img_path)
                
                time.sleep(capture_delay)
        
        # Store in database
        try:
            user_id = self.database.add_user(name, encodings)
            self.logger.info(f"✓ User {name} registered successfully with ID: {user_id}")
            print(f"\n{'='*60}")
            print(f"✓ Registration successful!")
            print(f"User ID: {user_id}")
            print(f"Name: {name}")
            print(f"Encodings stored: {len(encodings)}")
            print(f"{'='*60}\n")
            return True
        except Exception as e:
            self.logger.error(f"✗ Failed to register user: {e}")
            print(f"✗ Registration failed: {e}")
            return False
    
    def detection_mode(self):
        """Run continuous face detection and recognition"""
        self.logger.info("Starting detection mode...")
        
        print(f"\n{'='*60}")
        print("FACE DETECTION SYSTEM - ACTIVE")
        print(f"{'='*60}")
        print("Press 'q' to quit\n")
        
        detection_interval = self.config['face_detection']['detection_interval']
        frame_count = 0
        
        try:
            while True:
                # Capture frame
                frame = self.camera.capture_frame()
                if frame is None:
                    continue
                
                frame_count += 1
                
                # Process every Nth frame for performance
                if frame_count % detection_interval != 0:
                    continue
                
                # Detect faces
                face_locations = self.detector.detect_faces(frame)
                
                if len(face_locations) == 0:
                    continue
                
                self.logger.debug(f"Detected {len(face_locations)} face(s)")
                
                # Extract encodings for detected faces
                encodings = self.recognizer.extract_encoding(frame, face_locations)
                
                if encodings is None or len(encodings) == 0:
                    continue
                
                # Recognize each face
                for encoding, face_location in zip(encodings, face_locations):
                    result = self.recognizer.recognize_face(
                        encoding, 
                        self.database.get_all_encodings()
                    )
                    
                    if result['match_found']:
                        # Authorized access
                        user_info = self.database.get_user(result['user_id'])
                        confidence = result['confidence']
                        
                        self.logger.info(
                            f"✓ Access GRANTED - User: {user_info['name']} "
                            f"(Confidence: {confidence:.2%})"
                        )
                        
                        print(f"✓ AUTHORIZED: {user_info['name']} (Confidence: {confidence:.2%})")
                        
                        # Log access
                        self.database.log_access(
                            user_id=result['user_id'],
                            action='granted',
                            confidence=confidence
                        )
                        
                        # Trigger IoT actions
                        if self.iot_controller:
                            self.iot_controller.grant_access()
                    
                    else:
                        # Unauthorized access
                        self.logger.warning("✗ Access DENIED - Unknown person")
                        print("✗ UNAUTHORIZED: Unknown person detected")
                        
                        # Log denied access
                        self.database.log_access(
                            user_id=None,
                            action='denied',
                            confidence=0.0
                        )
                        
                        # Trigger alert
                        if self.iot_controller:
                            self.iot_controller.deny_access()
                        
                        # Save image for review
                        img_path = f"data/unauthorized_{int(time.time())}.jpg"
                        self.camera.save_frame(frame, img_path)
                
                # Small delay to reduce CPU usage
                time.sleep(0.1)
        
        except KeyboardInterrupt:
            self.logger.info("Detection mode stopped by user")
            print("\n\nStopping detection system...")
        except Exception as e:
            self.logger.error(f"Error in detection mode: {e}")
            raise
    
    def list_users(self):
        """List all registered users"""
        users = self.database.get_all_users()
        
        print(f"\n{'='*60}")
        print(f"REGISTERED USERS ({len(users)})")
        print(f"{'='*60}\n")
        
        if not users:
            print("No users registered yet.")
        else:
            for user in users:
                print(f"ID: {user['id']}")
                print(f"Name: {user['name']}")
                print(f"Registered: {user['created_at']}")
                print(f"Encodings: {user['encoding_count']}")
                print("-" * 60)
        
        print()
    
    def view_logs(self, date=None, limit=50):
        """View access logs"""
        logs = self.database.get_access_logs(date=date, limit=limit)
        
        print(f"\n{'='*60}")
        print(f"ACCESS LOGS (Last {limit})")
        print(f"{'='*60}\n")
        
        if not logs:
            print("No logs found.")
        else:
            for log in logs:
                timestamp = log['timestamp']
                action = log['action'].upper()
                user = log['user_name'] if log['user_name'] else 'Unknown'
                confidence = f"{log['confidence']:.2%}" if log['confidence'] else 'N/A'
                
                status_symbol = "✓" if action == "GRANTED" else "✗"
                
                print(f"{status_symbol} [{timestamp}] {action}")
                print(f"   User: {user} | Confidence: {confidence}")
                print("-" * 60)
        
        print()
    
    def cleanup(self):
        """Cleanup resources"""
        self.logger.info("Cleaning up resources...")
        
        if self.camera:
            self.camera.release()
        
        if self.iot_controller:
            self.iot_controller.cleanup()
        
        if self.database:
            self.database.close()
        
        self.logger.info("✓ Cleanup complete")

    def test_image(self, image_path: str):
        """Test a single image for face recognition"""
        import cv2
        if not os.path.exists(image_path):
            print(f"✗ Image not found: {image_path}")
            return False
        # Load image
        frame = cv2.imread(image_path)
        if frame is None:
            print(f"✗ Failed to read image: {image_path}")
            return False
        # Detect faces
        face_locations = self.detector.detect_faces(frame)
        if not face_locations:
            print("⚠ No face detected in the image.")
            return False
        # Extract encodings
        encodings = self.recognizer.extract_encoding(frame, face_locations)
        if not encodings:
            print("⚠ Could not extract face encodings.")
            return False
        # Compare each detected face
        known = self.database.get_all_encodings()
        any_match = False
        for idx, encoding in enumerate(encodings, start=1):
            result = self.recognizer.recognize_face(encoding, known)
            if result['match_found']:
                user = self.database.get_user(result['user_id'])
                print(f"✓ Face {idx}: MATCH - {user['name']} (Confidence: {result['confidence']:.2%})")
                any_match = True
            else:
                print(f"✗ Face {idx}: UNKNOWN (distance: {result['distance']:.4f})")
        return any_match


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="IoT Face Detection System",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        '--mode',
        choices=['detection', 'register', 'list', 'logs', 'delete', 'test_image'],
        default='detection',
        help='Operation mode (default: detection)'
    )
    
    parser.add_argument(
        '--name',
        type=str,
        help='User name for registration'
    )
    
    parser.add_argument(
        '--date',
        type=str,
        help='Date for log filtering (YYYY-MM-DD)'
    )
    
    parser.add_argument(
        '--limit',
        type=int,
        default=50,
        help='Number of log entries to display (default: 50)'
    )
    
    parser.add_argument(
        '--config',
        type=str,
        default='config/config.yaml',
        help='Path to configuration file'
    )
    parser.add_argument(
        '--image',
        type=str,
        help='Path to an image file for testing (used with test_image mode)'
    )
    
    args = parser.parse_args()
    
    # Initialize system
    try:
        system = FaceDetectionSystem(config_path=args.config)
    except Exception as e:
        print(f"✗ Failed to initialize system: {e}")
        sys.exit(1)
    
    try:
        # Execute requested operation
        if args.mode == 'register':
            if not args.name:
                print("✗ Error: --name is required for registration")
                sys.exit(1)
            system.register_user(args.name)
        elif args.mode == 'detection':
            system.detection_mode()
        elif args.mode == 'list':
            system.list_users()
        elif args.mode == 'logs':
            system.view_logs(date=args.date, limit=args.limit)
        elif args.mode == 'test_image':
            if not args.image:
                print("✗ Error: --image is required for test_image mode")
                sys.exit(1)
            success = system.test_image(args.image)
            if not success:
                sys.exit(1)
        elif args.mode == 'delete':
            if not args.name:
                print("✗ Error: --name is required for delete")
                sys.exit(1)
            system.delete_user(args.name)
    
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        sys.exit(1)
    finally:
        system.cleanup()


if __name__ == "__main__":
    main()
