"""
Face Recognition Module
Handles face encoding and recognition
"""

import numpy as np
from typing import List, Tuple, Optional, Dict
import pickle


class FaceRecognizer:
    """Face recognition using face_recognition library"""
    
    def __init__(self, config):
        """
        Initialize face recognizer
        
        Args:
            config: Recognition configuration dictionary
        """
        self.config = config
        self.tolerance = config.get('tolerance', 0.6)
        self.model = config.get('model', 'large')
        self.num_jitters = config.get('num_jitters', 1)
        
        try:
            import face_recognition
            self.face_recognition = face_recognition
            print(f"✓ Face recognizer initialized (tolerance: {self.tolerance})")
        except ImportError:
            raise ImportError(
                "face_recognition library is required. "
                "Install it with: pip install face-recognition"
            )
    
    def extract_encoding(self, frame: np.ndarray, 
                        face_locations: List[Tuple[int, int, int, int]]) -> Optional[List[np.ndarray]]:
        """
        Extract face encodings from frame
        
        Args:
            frame: Input image in BGR format
            face_locations: List of face locations (top, right, bottom, left)
        
        Returns:
            List of 128-dimensional face encodings, or None if failed
        """
        if not face_locations:
            return None
        
        try:
            # Convert BGR to RGB
            import cv2
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Extract encodings
            encodings = self.face_recognition.face_encodings(
                rgb_frame,
                known_face_locations=face_locations,
                num_jitters=self.num_jitters,
                model=self.model
            )
            
            return encodings if encodings else None
        
        except Exception as e:
            print(f"Error extracting face encoding: {e}")
            return None
    
    def recognize_face(self, face_encoding: np.ndarray, 
                      known_encodings: Dict[int, List[np.ndarray]]) -> Dict:
        """
        Recognize a face by comparing with known encodings
        
        Args:
            face_encoding: Face encoding to recognize
            known_encodings: Dictionary of {user_id: [encodings]}
        
        Returns:
            Dictionary with recognition results:
            {
                'match_found': bool,
                'user_id': int or None,
                'distance': float,
                'confidence': float
            }
        """
        if not known_encodings:
            return {
                'match_found': False,
                'user_id': None,
                'distance': float('inf'),
                'confidence': 0.0
            }
        
        best_match_user_id = None
        best_distance = float('inf')
        
        # Compare with all known encodings
        for user_id, user_encodings in known_encodings.items():
            for known_encoding in user_encodings:
                # Calculate face distance (Euclidean distance)
                distance = self.face_recognition.face_distance(
                    [known_encoding],
                    face_encoding
                )[0]
                
                # Track best match
                if distance < best_distance:
                    best_distance = distance
                    best_match_user_id = user_id
        
        # Check if best match is within tolerance
        match_found = best_distance <= self.tolerance
        
        # Calculate confidence (inverse of distance, normalized)
        confidence = max(0.0, 1.0 - best_distance) if match_found else 0.0
        
        return {
            'match_found': match_found,
            'user_id': best_match_user_id if match_found else None,
            'distance': best_distance,
            'confidence': confidence
        }
    
    def compare_faces(self, face_encoding: np.ndarray, 
                     known_encodings: List[np.ndarray]) -> Tuple[List[bool], List[float]]:
        """
        Compare a face encoding against multiple known encodings
        
        Args:
            face_encoding: Face encoding to compare
            known_encodings: List of known face encodings
        
        Returns:
            Tuple of (matches, distances)
            - matches: List of booleans indicating matches
            - distances: List of face distances
        """
        if not known_encodings:
            return [], []
        
        # Compare faces
        matches = self.face_recognition.compare_faces(
            known_encodings,
            face_encoding,
            tolerance=self.tolerance
        )
        
        # Calculate distances
        distances = self.face_recognition.face_distance(
            known_encodings,
            face_encoding
        )
        
        return matches, distances.tolist()
    
    def save_encodings(self, filepath: str, encodings: Dict[int, List[np.ndarray]]):
        """
        Save face encodings to file
        
        Args:
            filepath: Path to save encodings
            encodings: Dictionary of {user_id: [encodings]}
        """
        try:
            with open(filepath, 'wb') as f:
                pickle.dump(encodings, f)
            print(f"✓ Encodings saved to {filepath}")
        except Exception as e:
            print(f"Error saving encodings: {e}")
    
    def load_encodings(self, filepath: str) -> Dict[int, List[np.ndarray]]:
        """
        Load face encodings from file
        
        Args:
            filepath: Path to load encodings from
        
        Returns:
            Dictionary of {user_id: [encodings]}
        """
        try:
            with open(filepath, 'rb') as f:
                encodings = pickle.load(f)
            print(f"✓ Encodings loaded from {filepath}")
            return encodings
        except FileNotFoundError:
            print(f"⚠ Encodings file not found: {filepath}")
            return {}
        except Exception as e:
            print(f"Error loading encodings: {e}")
            return {}
    
    def get_face_landmarks(self, frame: np.ndarray, 
                          face_location: Tuple[int, int, int, int]) -> Optional[Dict]:
        """
        Get facial landmarks for a face
        
        Args:
            frame: Input image in BGR format
            face_location: Face location (top, right, bottom, left)
        
        Returns:
            Dictionary of facial landmarks or None
        """
        try:
            import cv2
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            landmarks = self.face_recognition.face_landmarks(
                rgb_frame,
                face_locations=[face_location]
            )
            
            return landmarks[0] if landmarks else None
        
        except Exception as e:
            print(f"Error getting face landmarks: {e}")
            return None
