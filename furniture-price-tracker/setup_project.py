#!/usr/bin/env python3
"""
Project setup script for Furniture Price Tracker
This script helps with initial project setup and environment validation
"""
import os
import sys
import subprocess
import logging
from pathlib import Path


def setup_logging():
    """Setup logging for setup script"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger(__name__)


def check_python_version():
    """Check if Python version is 3.9+"""
    if sys.version_info < (3, 9):
        raise RuntimeError("Python 3.9 or higher is required")
    return True


def create_directories():
    """Create necessary directories"""
    directories = [
        'logs',
        'app/models',
        'app/parsers', 
        'app/scheduler',
        'app/web',
        'app/utils',
        'tests',
        'config'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
    
    return True


def check_database_connection():
    """Check if database connection parameters are configured"""
    try:
        from config.settings import Config
        db_url = Config.DATABASE_URL
        if 'postgresql://' not in db_url:
            return False
        return True
    except Exception:
        return False


def validate_environment():
    """Validate that all required environment components are available"""
    logger = setup_logging()
    
    try:
        # Check Python version
        logger.info("Checking Python version...")
        check_python_version()
        logger.info(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
        
        # Create directories
        logger.info("Creating project directories...")
        create_directories()
        logger.info("✓ Project directories created")
        
        # Check if .env exists
        if not os.path.exists('.env'):
            logger.warning("⚠ .env file not found. Please copy .env.example to .env and configure")
        else:
            logger.info("✓ .env file found")
        
        # Check database configuration
        logger.info("Checking database configuration...")
        if check_database_connection():
            logger.info("✓ Database configuration looks valid")
        else:
            logger.warning("⚠ Database configuration may need adjustment")
        
        logger.info("✓ Project setup validation completed successfully")
        return True
        
    except Exception as e:
        logger.error(f"✗ Setup validation failed: {e}")
        return False


if __name__ == '__main__':
    success = validate_environment()
    sys.exit(0 if success else 1)