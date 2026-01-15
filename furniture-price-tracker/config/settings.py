"""
Configuration settings for Furniture Price Tracker
"""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    
    # Database
    DATABASE_URL = os.environ.get('DATABASE_URL') or 'postgresql://user:password@localhost/furniture_tracker'
    
    # Parsing settings
    PARSING_DELAY = int(os.environ.get('PARSING_DELAY', 1))  # seconds between requests
    MAX_RETRIES = int(os.environ.get('MAX_RETRIES', 3))
    REQUEST_TIMEOUT = int(os.environ.get('REQUEST_TIMEOUT', 30))
    
    # Scheduler settings
    SCHEDULER_TIMEZONE = os.environ.get('SCHEDULER_TIMEZONE', 'Europe/Moscow')
    PARSING_SCHEDULE_HOUR = int(os.environ.get('PARSING_SCHEDULE_HOUR', 2))  # 2 AM
    PARSING_SCHEDULE_DAY = int(os.environ.get('PARSING_SCHEDULE_DAY', 0))  # Monday
    
    # Logging
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'logs/app.log')


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    DATABASE_URL = os.environ.get('DEV_DATABASE_URL') or 'postgresql://user:password@localhost/furniture_tracker_dev'


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False


class TestConfig(Config):
    """Test configuration"""
    TESTING = True
    DATABASE_URL = os.environ.get('TEST_DATABASE_URL') or 'postgresql://user:password@localhost/furniture_tracker_test'


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestConfig,
    'default': DevelopmentConfig
}