"""
Configuration loader utility
Loads and validates configuration from YAML file
"""

import yaml
import os


def load_config(config_path='config/config.yaml'):
    """
    Load configuration from YAML file
    
    Args:
        config_path: Path to configuration file
    
    Returns:
        Configuration dictionary
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        
        # Validate required sections
        required_sections = [
            'camera',
            'face_detection',
            'face_recognition',
            'database',
            'gpio',
            'logging'
        ]
        
        for section in required_sections:
            if section not in config:
                raise ValueError(f"Missing required configuration section: {section}")
        
        print(f"✓ Configuration loaded from {config_path}")
        return config
    
    except yaml.YAMLError as e:
        raise Exception(f"Error parsing configuration file: {e}")
    except Exception as e:
        raise Exception(f"Error loading configuration: {e}")


def save_config(config, config_path='config/config.yaml'):
    """
    Save configuration to YAML file
    
    Args:
        config: Configuration dictionary
        config_path: Path to save configuration file
    """
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(config_path), exist_ok=True)
        
        with open(config_path, 'w') as f:
            yaml.dump(config, f, default_flow_style=False, sort_keys=False)
        
        print(f"✓ Configuration saved to {config_path}")
    
    except Exception as e:
        raise Exception(f"Error saving configuration: {e}")


def get_config_value(config, key_path, default=None):
    """
    Get configuration value using dot notation
    
    Args:
        config: Configuration dictionary
        key_path: Dot-separated key path (e.g., 'camera.resolution.width')
        default: Default value if key not found
    
    Returns:
        Configuration value or default
    """
    keys = key_path.split('.')
    value = config
    
    for key in keys:
        if isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return default
    
    return value
