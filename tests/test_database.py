"""
Unit tests for database module
"""

import unittest
import sys
import os
import tempfile
import numpy as np

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from database import Database


class TestDatabase(unittest.TestCase):
    """Test cases for Database class"""
    
    def setUp(self):
        """Setup test fixtures"""
        # Create temporary database
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        self.config = {
            'type': 'sqlite',
            'path': self.temp_db.name
        }
        
        self.db = Database(self.config)
    
    def tearDown(self):
        """Cleanup test fixtures"""
        self.db.close()
        os.unlink(self.temp_db.name)
    
    def test_database_initialization(self):
        """Test database initialization"""
        self.assertIsNotNone(self.db)
        self.assertIsNotNone(self.db.conn)
    
    def test_add_user(self):
        """Test adding a user"""
        # Create dummy encodings
        encodings = [np.random.rand(128) for _ in range(3)]
        
        user_id = self.db.add_user('Test User', encodings)
        self.assertIsNotNone(user_id)
        self.assertGreater(user_id, 0)
    
    def test_get_user(self):
        """Test retrieving user"""
        encodings = [np.random.rand(128) for _ in range(2)]
        user_id = self.db.add_user('John Doe', encodings)
        
        user = self.db.get_user(user_id)
        self.assertIsNotNone(user)
        self.assertEqual(user['name'], 'John Doe')
    
    def test_get_all_users(self):
        """Test getting all users"""
        encodings = [np.random.rand(128)]
        
        self.db.add_user('User 1', encodings)
        self.db.add_user('User 2', encodings)
        
        users = self.db.get_all_users()
        self.assertEqual(len(users), 2)
    
    def test_log_access(self):
        """Test logging access"""
        encodings = [np.random.rand(128)]
        user_id = self.db.add_user('Test User', encodings)
        
        self.db.log_access(user_id, 'granted', 0.95)
        
        logs = self.db.get_access_logs(limit=10)
        self.assertEqual(len(logs), 1)
        self.assertEqual(logs[0]['action'], 'granted')


if __name__ == '__main__':
    unittest.main()
