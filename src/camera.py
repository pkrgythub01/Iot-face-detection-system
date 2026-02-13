"""
Camera Module
Handles camera operations for Pi Camera and USB webcams
"""

import cv2
import numpy as np
import os
from typing import Optional


class Camera:
    """Camera interface for capturing frames"""
    
    def __init__(self, config):
        """
        Initialize camera
        
        Args:
            config: Camera configuration dictionary
        """
        self.config = config
        self.device_id = config.get('device_id', 0)
        self.resolution = config.get('resolution', {'width': 640, 'height': 480})
        self.fps = config.get('fps', 15)
        self.rotation = config.get('rotation', 0)
        self.flip_horizontal = config.get('flip_horizontal', False)
        self.flip_vertical = config.get('flip_vertical', False)
        
        # Try to detect if we're using Pi Camera
        self.use_picamera = (self.device_id == 'pi')
        self.camera = None
        self.picamera_array = None
        
        self._initialize_camera()
    
    def _initialize_camera(self):
        """Initialize the appropriate camera"""
        if self.use_picamera:
            self._initialize_picamera()
        else:
            self._initialize_opencv_camera()
    
    def _initialize_picamera(self):
        """Initialize Raspberry Pi Camera"""
        try:
            from picamera.array import PiRGBArray
            from picamera import PiCamera
            
            self.camera = PiCamera()
            self.camera.resolution = (
                self.resolution['width'],
                self.resolution['height']
            )
            self.camera.framerate = self.fps
            
            if self.rotation in [0, 90, 180, 270]:
                self.camera.rotation = self.rotation
            
            # Allow camera to warm up
            import time
            time.sleep(0.1)
            
            # Create array for capturing
            self.picamera_array = PiRGBArray(self.camera)
            
            print(f"✓ Pi Camera initialized: {self.resolution['width']}x{self.resolution['height']} @ {self.fps}fps")
        
        except ImportError:
            print("⚠ picamera library not found. Falling back to OpenCV camera.")
            self.use_picamera = False
            self._initialize_opencv_camera()
        except Exception as e:
            print(f"⚠ Failed to initialize Pi Camera: {e}")
            print("Falling back to OpenCV camera.")
            self.use_picamera = False
            self._initialize_opencv_camera()
    
    def _initialize_opencv_camera(self):
        """Initialize OpenCV camera (USB webcam)"""
        try:
            self.camera = cv2.VideoCapture(self.device_id)
            
            if not self.camera.isOpened():
                raise Exception(f"Could not open camera device {self.device_id}")
            
            # Set camera properties
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution['width'])
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution['height'])
            self.camera.set(cv2.CAP_PROP_FPS, self.fps)
            
            # Verify settings
            actual_width = int(self.camera.get(cv2.CAP_PROP_FRAME_WIDTH))
            actual_height = int(self.camera.get(cv2.CAP_PROP_FRAME_HEIGHT))
            
            print(f"✓ OpenCV Camera initialized: {actual_width}x{actual_height}")
        
        except Exception as e:
            raise Exception(f"Failed to initialize camera: {e}")
    
    def capture_frame(self) -> Optional[np.ndarray]:
        """
        Capture a single frame from camera
        
        Returns:
            numpy.ndarray: Captured frame in BGR format, or None if failed
        """
        if self.use_picamera:
            return self._capture_frame_picamera()
        else:
            return self._capture_frame_opencv()
    
    def _capture_frame_picamera(self) -> Optional[np.ndarray]:
        """Capture frame from Pi Camera"""
        try:
            self.picamera_array.truncate(0)
            self.camera.capture(self.picamera_array, format='bgr', use_video_port=True)
            frame = self.picamera_array.array
            
            return self._apply_transforms(frame)
        
        except Exception as e:
            print(f"Error capturing frame from Pi Camera: {e}")
            return None
    
    def _capture_frame_opencv(self) -> Optional[np.ndarray]:
        """Capture frame from OpenCV camera"""
        try:
            ret, frame = self.camera.read()
            
            if not ret or frame is None:
                return None
            
            return self._apply_transforms(frame)
        
        except Exception as e:
            print(f"Error capturing frame: {e}")
            return None
    
    def _apply_transforms(self, frame: np.ndarray) -> np.ndarray:
        """Apply rotation and flip transformations"""
        # Apply rotation (for OpenCV cameras, Pi Camera handles rotation internally)
        if not self.use_picamera and self.rotation != 0:
            if self.rotation == 90:
                frame = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)
            elif self.rotation == 180:
                frame = cv2.rotate(frame, cv2.ROTATE_180)
            elif self.rotation == 270:
                frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
        
        # Apply flips
        if self.flip_horizontal:
            frame = cv2.flip(frame, 1)
        
        if self.flip_vertical:
            frame = cv2.flip(frame, 0)
        
        return frame
    
    def save_frame(self, frame: np.ndarray, filepath: str) -> bool:
        """
        Save frame to file
        
        Args:
            frame: Frame to save
            filepath: Path where to save the image
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            # Save image
            success = cv2.imwrite(filepath, frame)
            return success
        
        except Exception as e:
            print(f"Error saving frame: {e}")
            return False
    
    def get_video_stream(self):
        """
        Get video stream generator for continuous capture
        
        Yields:
            numpy.ndarray: Video frames
        """
        while True:
            frame = self.capture_frame()
            if frame is not None:
                yield frame
    
    def release(self):
        """Release camera resources"""
        if self.camera is not None:
            if self.use_picamera:
                self.camera.close()
            else:
                self.camera.release()
            
            print("✓ Camera released")
    
    def __del__(self):
        """Destructor to ensure camera is released"""
        self.release()
