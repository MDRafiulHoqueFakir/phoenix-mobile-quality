"""
Configuration Loader Utility
Loads configuration from properties files and environment variables
"""
import os
import re
from typing import Dict, Optional
from pathlib import Path


class ConfigLoader:
    """Loads and manages configuration from properties files"""
    
    def __init__(self, config_file: str = "config/app.properties"):
        """
        Initialize ConfigLoader with configuration file path
        
        Args:
            config_file: Path to the properties file
        """
        self.config_file = config_file
        self.config: Dict[str, str] = {}
        self._load_config()
    
    def _load_config(self):
        """Load configuration from properties file"""
        config_path = Path(__file__).parent.parent / self.config_file
        
        if not config_path.exists():
            # Try to load from current directory
            config_path = Path(self.config_file)
        
        if config_path.exists():
            with open(config_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    # Skip comments and empty lines
                    if line and not line.startswith('#'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            key = key.strip()
                            value = value.strip()
                            # Override with environment variable if exists
                            env_value = os.getenv(key.replace('.', '_').upper())
                            self.config[key] = env_value if env_value else value
    
    def get(self, key: str, default: Optional[str] = None) -> Optional[str]:
        """
        Get configuration value by key
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        return self.config.get(key, default)
    
    def get_boolean(self, key: str, default: bool = False) -> bool:
        """
        Get boolean configuration value
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Boolean value
        """
        value = self.get(key, str(default)).lower()
        return value in ('true', '1', 'yes', 'on')
    
    def get_int(self, key: str, default: int = 0) -> int:
        """
        Get integer configuration value
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Integer value
        """
        try:
            return int(self.get(key, str(default)))
        except ValueError:
            return default


class LocatorLoader:
    """Loads locators from properties file"""
    
    def __init__(self, locator_file: str = "config/locators.properties"):
        """
        Initialize LocatorLoader with locator file path
        
        Args:
            locator_file: Path to the locators properties file
        """
        self.locator_file = locator_file
        self.locators: Dict[str, tuple] = {}
        self._load_locators()
    
    def _load_locators(self):
        """Load locators from properties file"""
        locator_path = Path(__file__).parent.parent / self.locator_file
        
        if not locator_path.exists():
            locator_path = Path(self.locator_file)
        
        if locator_path.exists():
            with open(locator_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            key = key.strip()
                            value = value.strip()
                            # Parse locator strategy and value
                            if ':' in value:
                                strategy, locator_value = value.split(':', 1)
                                self.locators[key] = (strategy.strip(), locator_value.strip())
    
    def get(self, key: str) -> Optional[tuple]:
        """
        Get locator by key
        
        Args:
            key: Locator key
            
        Returns:
            Tuple of (strategy, value) or None
        """
        return self.locators.get(key)


# Global configuration instances
config = ConfigLoader()
locators = LocatorLoader()

