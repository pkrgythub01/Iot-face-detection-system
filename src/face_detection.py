"""
Face Detection Module
Detects faces in images using various algorithms
"""

import cv2
import numpy as np
from typing import List, Tuple


class FaceDetector:
    """Face detection using OpenCV"""
    
    def __init__(self, config):
        """
        Initialize face detector
        
        Args:
            config: Detection configuration dictionary
        """
        self.config = config
        self.method = config.get('method', 'hog')
        self.scale_factor = config.get('scale_factor', 0.5)
        self.min_face_size = config.get('min_face_size', 50)
        
        # Initialize face detection models
        if self.method == 'haar':
            self._init_haar_cascade()
        elif self.method == 'hog':
            # HOG is provided by face_recognition library
            pass
        elif self.method == 'cnn':
            # CNN is provided by face_recognition library (requires dlib)
            pass
        
        print(f"✓ Face detector initialized (method: {self.method})")
    
    def _init_haar_cascade(self):
        """Initialize Haar Cascade classifier"""
        try:
            # Load pre-trained Haar Cascade model
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            self.face_cascade = cv2.CascadeClassifier(cascade_path)
            
            if self.face_cascade.empty():
                raise Exception("Failed to load Haar Cascade classifier")
            
        except Exception as e:
            raise Exception(f"Failed to initialize Haar Cascade: {e}")
    
    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Detect faces in frame
        
        Args:
            frame: Input image in BGR format
        
        Returns:
            List of face locations as (top, right, bottom, left) tuples
        """
        if frame is None or frame.size == 0:
            return []
        
        if self.method == 'haar':
            return self._detect_faces_haar(frame)
        else:
            # Use face_recognition library for HOG/CNN
            return self._detect_faces_face_recognition(frame)
    
    def _detect_faces_haar(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """Detect faces using Haar Cascade"""
        try:
            # Convert to grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Resize for faster processing
            if self.scale_factor < 1.0:
                small_frame = cv2.resize(
                    gray,
                    (0, 0),
                    fx=self.scale_factor,
                    fy=self.scale_factor
                )
            else:
                small_frame = gray
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                small_frame,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(self.min_face_size, self.min_face_size)
            )
            
            # Convert (x, y, w, h) to (top, right, bottom, left)
            face_locations = []
            for (x, y, w, h) in faces:
                # Scale back to original size
                if self.scale_factor < 1.0:
                    x = int(x / self.scale_factor)
                    y = int(y / self.scale_factor)
                    w = int(w / self.scale_factor)
                    h = int(h / self.scale_factor)
                
                # Convert to (top, right, bottom, left)
                top = y
                right = x + w
                bottom = y + h
                left = x
                
                face_locations.append((top, right, bottom, left))
            
            return face_locations
        
        except Exception as e:
            print(f"Error in Haar Cascade detection: {e}")
            return []
    
    def _detect_faces_face_recognition(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """Detect faces using face_recognition library (HOG/CNN)"""
        try:
            import face_recognition
            
            # Resize frame for faster processing
            if self.scale_factor < 1.0:
                small_frame = cv2.resize(
                    frame,
                    (0, 0),
                    fx=self.scale_factor,
                    fy=self.scale_factor
                )
            else:
                small_frame = frame
            
            # Convert BGR to RGB (face_recognition uses RGB)
            rgb_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
            
            # Detect faces
            model = 'hog' if self.method == 'hog' else 'cnn'
            face_locations = face_recognition.face_locations(rgb_frame, model=model)
            
            # Scale back to original size if needed
            if self.scale_factor < 1.0:
                face_locations = [
                    (
                        int(top / self.scale_factor),
                        int(right / self.scale_factor),
                        int(bottom / self.scale_factor),
                        int(left / self.scale_factor)
                    )
                    for (top, right, bottom, left) in face_locations
                ]
            
            return face_locations
        
        except ImportError:
            print("⚠ face_recognition library not available, falling back to Haar Cascade")
            self.method = 'haar'
            self._init_haar_cascade()
            return self._detect_faces_haar(frame)
        except Exception as e:
            print(f"Error in face_recognition detection: {e}")
            return []
    
    def draw_faces(self, frame: np.ndarray, face_locations: List[Tuple[int, int, int, int]], 
                   labels: List[str] = None, color: Tuple[int, int, int] = (0, 255, 0)) -> np.ndarray:
        """
        Draw bounding boxes around detected faces
        
        Args:
            frame: Input image
            face_locations: List of face locations (top, right, bottom, left)
            labels: Optional list of labels for each face
            color: BGR color tuple for bounding box
        
        Returns:
            Frame with drawn bounding boxes
        """
        output_frame = frame.copy()
        
        for i, (top, right, bottom, left) in enumerate(face_locations):
            # Draw rectangle
            cv2.rectangle(output_frame, (left, top), (right, bottom), color, 2)
            
            # Draw label if provided
            if labels and i < len(labels):
                label = labels[i]
                
                # Draw label background
                label_height = 25
                cv2.rectangle(
                    output_frame,
                    (left, bottom),
                    (right, bottom + label_height),
                    color,
                    cv2.FILLED
                )
                
                # Draw label text
                font = cv2.FONT_HERSHEY_DUPLEX
                cv2.putText(
                    output_frame,
                    label,
                    (left + 6, bottom + 18),
                    font,
                    0.5,
                    (255, 255, 255),
                    1
                )
        
        return output_frame
    
    def get_face_region(self, frame: np.ndarray, face_location: Tuple[int, int, int, int]) -> np.ndarray:
        """
        Extract face region from frame
        
        Args:
            frame: Input image
            face_location: Face location as (top, right, bottom, left)
        
        Returns:
            Cropped face region
        """
        top, right, bottom, left = face_location
        
        # Ensure coordinates are within frame bounds
        height, width = frame.shape[:2]
        top = max(0, top)
        left = max(0, left)
        bottom = min(height, bottom)
        right = min(width, right)
        
        # Extract face region
        face_region = frame[top:bottom, left:right]
        
        return face_region
