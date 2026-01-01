"""
Configuration module for Weather Pipeline
Loads and validates environment variables
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for weather pipeline"""
    
    # Weather API Configuration
    WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')
    WEATHER_API_URL = os.getenv('WEATHER_API_URL', 'http://api.weatherstack.com/current')
    DEFAULT_CITY = os.getenv('DEFAULT_CITY', 'Dusseldorf')
    
    # PostgreSQL Configuration
    POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'db')
    POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5432')
    POSTGRES_DB = os.getenv('POSTGRES_DB', 'weather_db')
    POSTGRES_USER = os.getenv('POSTGRES_USER', 'db_user')
    POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'db_password')
    
    # API Request Configuration
    REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', '10'))
    MAX_RETRIES = int(os.getenv('MAX_RETRIES', '3'))
    
    @classmethod
    def validate(cls):
        """Validate that required configuration is present"""
        if not cls.WEATHER_API_KEY:
            raise ValueError("WEATHER_API_KEY is required but not set in environment variables")
        
        if not cls.POSTGRES_PASSWORD:
            raise ValueError("POSTGRES_PASSWORD is required but not set")
        
        return True
    
    @classmethod
    def get_db_connection_string(cls):
        """Generate PostgreSQL connection string"""
        return f"postgresql://{cls.POSTGRES_USER}:{cls.POSTGRES_PASSWORD}@{cls.POSTGRES_HOST}:{cls.POSTGRES_PORT}/{cls.POSTGRES_DB}"
