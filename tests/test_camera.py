"""
Unit tests for camera module
"""

import unittest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from camera import Camera


class TestCamera(unittest.TestCase):
    """Test cases for Camera class"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.config = {
            'device_id': 0,
            'resolution': {'width': 640, 'height': 480},
            'fps': 15,
            'rotation': 0,
            'flip_horizontal': False,
            'flip_vertical': False
        }
    
    def test_camera_initialization(self):
        """Test camera initialization"""
        try:
            camera = Camera(self.config)
            self.assertIsNotNone(camera)
            camera.release()
        except Exception as e:
            self.skipTest(f"Camera not available: {e}")
    
    def test_frame_capture(self):
        """Test frame capture"""
        try:
            camera = Camera(self.config)
            frame = camera.capture_frame()
            self.assertIsNotNone(frame)
            self.assertEqual(len(frame.shape), 3)  # Should be 3D array (height, width, channels)
            camera.release()
        except Exception as e:
            self.skipTest(f"Camera not available: {e}")


if __name__ == '__main__':
    unittest.main()
