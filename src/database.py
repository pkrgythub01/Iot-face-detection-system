"""
Database Module
Handles all database operations for users and access logs
"""

import sqlite3
import json
import numpy as np
from datetime import datetime
from typing import List, Dict, Optional
import os


class Database:
    def delete_user(self, name):
        """Delete user and related records from database"""
        conn = self.conn
        c = conn.cursor()
        c.execute("DELETE FROM users WHERE name = ?", (name,))
        c.execute("DELETE FROM encodings WHERE name = ?", (name,))
        c.execute("DELETE FROM access_logs WHERE user_name = ?", (name,))
        conn.commit()
    """SQLite database manager for face detection system"""
    
    def __init__(self, config):
        """
        Initialize database connection
        
        Args:
            config: Database configuration dictionary
        """
        self.config = config
        self.db_type = config.get('type', 'sqlite')
        self.db_path = config.get('path', 'data/database.db')
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        # Connect to database
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row  # Enable column access by name
        self.cursor = self.conn.cursor()
        
        # Create tables
        self._create_tables()
        
        print(f"✓ Database initialized: {self.db_path}")
    
    def _create_tables(self):
        """Create necessary database tables"""
        
        # Users table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Face encodings table (multiple encodings per user)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS face_encodings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                encoding BLOB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            )
        ''')
        
        # Access logs table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS access_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                action TEXT NOT NULL,
                confidence REAL,
                image_path TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
            )
        ''')
        
        # System events table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT NOT NULL,
                description TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
    
    def add_user(self, name: str, encodings: List[np.ndarray]) -> int:
        """
        Add a new user with face encodings
        
        Args:
            name: User's name
            encodings: List of face encodings
        
        Returns:
            User ID
        """
        try:
            # Insert user
            self.cursor.execute(
                'INSERT INTO users (name) VALUES (?)',
                (name,)
            )
            user_id = self.cursor.lastrowid
            
            # Insert encodings
            for encoding in encodings:
                encoding_blob = encoding.tobytes()
                self.cursor.execute(
                    'INSERT INTO face_encodings (user_id, encoding) VALUES (?, ?)',
                    (user_id, encoding_blob)
                )
            
            self.conn.commit()
            
            # Log event
            self.log_system_event('user_registered', f'User {name} registered with {len(encodings)} encodings')
            
            return user_id
        
        except sqlite3.IntegrityError:
            raise Exception(f"User with name '{name}' already exists")
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"Failed to add user: {e}")
    
    def get_user(self, user_id: int) -> Optional[Dict]:
        """
        Get user information by ID
        
        Args:
            user_id: User ID
        
        Returns:
            User information dictionary or None
        """
        self.cursor.execute(
            'SELECT * FROM users WHERE id = ?',
            (user_id,)
        )
        row = self.cursor.fetchone()
        
        if row:
            return dict(row)
        return None
    
    def get_user_by_name(self, name: str) -> Optional[Dict]:
        """
        Get user information by name
        
        Args:
            name: User's name
        
        Returns:
            User information dictionary or None
        """
        self.cursor.execute(
            'SELECT * FROM users WHERE name = ?',
            (name,)
        )
        row = self.cursor.fetchone()
        
        if row:
            return dict(row)
        return None
    
    def get_all_users(self) -> List[Dict]:
        """
        Get all registered users
        
        Returns:
            List of user dictionaries
        """
        self.cursor.execute('''
            SELECT u.*, COUNT(fe.id) as encoding_count
            FROM users u
            LEFT JOIN face_encodings fe ON u.id = fe.user_id
            GROUP BY u.id
            ORDER BY u.created_at DESC
        ''')
        
        rows = self.cursor.fetchall()
        return [dict(row) for row in rows]
    
    def get_user_encodings(self, user_id: int) -> List[np.ndarray]:
        """
        Get all face encodings for a user
        
        Args:
            user_id: User ID
        
        Returns:
            List of face encodings
        """
        self.cursor.execute(
            'SELECT encoding FROM face_encodings WHERE user_id = ?',
            (user_id,)
        )
        
        rows = self.cursor.fetchall()
        encodings = []
        
        for row in rows:
            # Convert blob back to numpy array
            encoding = np.frombuffer(row['encoding'], dtype=np.float64)
            encodings.append(encoding)
        
        return encodings
    
    def get_all_encodings(self) -> Dict[int, List[np.ndarray]]:
        """
        Get all face encodings for all users
        
        Returns:
            Dictionary of {user_id: [encodings]}
        """
        self.cursor.execute('SELECT user_id, encoding FROM face_encodings')
        rows = self.cursor.fetchall()
        
        encodings_dict = {}
        
        for row in rows:
            user_id = row['user_id']
            encoding = np.frombuffer(row['encoding'], dtype=np.float64)
            
            if user_id not in encodings_dict:
                encodings_dict[user_id] = []
            
            encodings_dict[user_id].append(encoding)
        
        return encodings_dict
    
    def delete_user(self, user_id: int) -> bool:
        """
        Delete a user and their encodings
        
        Args:
            user_id: User ID
        
        Returns:
            True if successful
        """
        try:
            user = self.get_user(user_id)
            if not user:
                return False
            
            self.cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
            self.conn.commit()
            
            self.log_system_event('user_deleted', f'User {user["name"]} (ID: {user_id}) deleted')
            
            return True
        except Exception as e:
            self.conn.rollback()
            print(f"Error deleting user: {e}")
            return False
    
    def log_access(self, user_id: Optional[int], action: str, 
                   confidence: float = 0.0, image_path: Optional[str] = None):
        """
        Log an access attempt
        
        Args:
            user_id: User ID (None for unknown)
            action: Action taken ('granted' or 'denied')
            confidence: Recognition confidence
            image_path: Path to captured image
        """
        try:
            self.cursor.execute(
                '''INSERT INTO access_logs 
                   (user_id, action, confidence, image_path) 
                   VALUES (?, ?, ?, ?)''',
                (user_id, action, confidence, image_path)
            )
            self.conn.commit()
        except Exception as e:
            print(f"Error logging access: {e}")
    
    def get_access_logs(self, date: Optional[str] = None, 
                       limit: int = 50) -> List[Dict]:
        """
        Get access logs
        
        Args:
            date: Filter by date (YYYY-MM-DD format)
            limit: Maximum number of logs to return
        
        Returns:
            List of access log dictionaries
        """
        query = '''
            SELECT 
                al.*,
                u.name as user_name
            FROM access_logs al
            LEFT JOIN users u ON al.user_id = u.id
        '''
        
        params = []
        
        if date:
            query += ' WHERE DATE(al.timestamp) = ?'
            params.append(date)
        
        query += ' ORDER BY al.timestamp DESC LIMIT ?'
        params.append(limit)
        
        self.cursor.execute(query, params)
        rows = self.cursor.fetchall()
        
        return [dict(row) for row in rows]
    
    def log_system_event(self, event_type: str, description: str):
        """
        Log a system event
        
        Args:
            event_type: Type of event
            description: Event description
        """
        try:
            self.cursor.execute(
                'INSERT INTO system_events (event_type, description) VALUES (?, ?)',
                (event_type, description)
            )
            self.conn.commit()
        except Exception as e:
            print(f"Error logging system event: {e}")
    
    def get_statistics(self) -> Dict:
        """
        Get system statistics
        
        Returns:
            Dictionary with various statistics
        """
        stats = {}
        
        # Total users
        self.cursor.execute('SELECT COUNT(*) as count FROM users')
        stats['total_users'] = self.cursor.fetchone()['count']
        
        # Total access logs
        self.cursor.execute('SELECT COUNT(*) as count FROM access_logs')
        stats['total_access_logs'] = self.cursor.fetchone()['count']
        
        # Access logs today
        self.cursor.execute(
            "SELECT COUNT(*) as count FROM access_logs WHERE DATE(timestamp) = DATE('now')"
        )
        stats['access_logs_today'] = self.cursor.fetchone()['count']
        
        # Granted vs denied
        self.cursor.execute('SELECT action, COUNT(*) as count FROM access_logs GROUP BY action')
        for row in self.cursor.fetchall():
            stats[f'access_{row["action"]}'] = row['count']
        
        return stats
    
    def backup_database(self, backup_path: str):
        """
        Create a backup of the database
        
        Args:
            backup_path: Path where to save the backup
        """
        try:
            import shutil
            os.makedirs(os.path.dirname(backup_path), exist_ok=True)
            shutil.copy2(self.db_path, backup_path)
            print(f"✓ Database backed up to {backup_path}")
        except Exception as e:
            print(f"Error backing up database: {e}")
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            print("✓ Database connection closed")
    
    def __del__(self):
        """Destructor to ensure connection is closed"""
        self.close()
