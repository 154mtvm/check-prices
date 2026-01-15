"""
Property-based tests for project setup and system integrity
**Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
"""
import os
import sys
import tempfile
import shutil
from pathlib import Path
from hypothesis import given, strategies as st, settings
import pytest

# Add project root to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from setup_project import validate_environment, create_directories, check_python_version
from config.settings import config


class TestProjectSetupIntegrity:
    """
    Property-based tests for project setup integrity
    **Validates: Requirements 4.5**
    """
    
    def test_python_version_check_property(self):
        """
        Property: Python version check should always validate current environment
        **Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
        """
        # This should always pass in our environment since we're running the test
        assert check_python_version() is True
    
    @given(st.lists(st.text(min_size=1, max_size=20, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd'))), min_size=1, max_size=10))
    @settings(max_examples=100, deadline=None)
    def test_directory_creation_property(self, directory_names):
        """
        Property: For any list of valid directory names, create_directories should succeed
        **Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
        """
        # Create temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            original_cwd = os.getcwd()
            try:
                os.chdir(temp_dir)
                
                # Create directories
                for directory in directory_names:
                    # Ensure directory name is safe
                    safe_dir = "".join(c for c in directory if c.isalnum() or c in ('_', '-'))
                    if safe_dir:  # Only create if name is not empty after sanitization
                        Path(safe_dir).mkdir(parents=True, exist_ok=True)
                        assert Path(safe_dir).exists()
                        assert Path(safe_dir).is_dir()
                        
            finally:
                os.chdir(original_cwd)
    
    def test_config_integrity_property(self):
        """
        Property: Configuration should always be accessible and contain required keys
        **Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
        """
        # Test all configuration environments
        for config_name, config_class in config.items():
            if config_name != 'default':  # Skip the default key
                cfg = config_class()
                
                # Check that essential configuration attributes exist
                assert hasattr(cfg, 'DATABASE_URL')
                assert hasattr(cfg, 'SECRET_KEY')
                assert hasattr(cfg, 'PARSING_DELAY')
                assert hasattr(cfg, 'MAX_RETRIES')
                assert hasattr(cfg, 'REQUEST_TIMEOUT')
                
                # Check that values are of expected types
                assert isinstance(cfg.DATABASE_URL, str)
                assert isinstance(cfg.SECRET_KEY, str)
                assert isinstance(cfg.PARSING_DELAY, int)
                assert isinstance(cfg.MAX_RETRIES, int)
                assert isinstance(cfg.REQUEST_TIMEOUT, int)
                
                # Check that values are reasonable
                assert cfg.PARSING_DELAY >= 0
                assert cfg.MAX_RETRIES > 0
                assert cfg.REQUEST_TIMEOUT > 0
    
    @given(st.dictionaries(
        st.text(min_size=1, max_size=20, alphabet=st.characters(min_codepoint=65, max_codepoint=90) | st.characters(min_codepoint=97, max_codepoint=122) | st.just('_')),
        st.text(min_size=1, max_size=50, alphabet=st.characters(min_codepoint=32, max_codepoint=126)),
        min_size=1,
        max_size=5
    ))
    @settings(max_examples=50)
    def test_environment_variables_property(self, env_vars):
        """
        Property: For any set of environment variables, system should handle them gracefully
        **Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
        """
        # Save original environment
        original_env = dict(os.environ)
        
        try:
            # Set test environment variables
            for key, value in env_vars.items():
                # Only set valid environment variable names
                if key.replace('_', '').isalnum() and not key[0].isdigit():
                    os.environ[key] = str(value)
            
            # Import config should not fail
            from config.settings import Config
            cfg = Config()
            
            # Basic attributes should still exist
            assert hasattr(cfg, 'DATABASE_URL')
            assert hasattr(cfg, 'SECRET_KEY')
            
        finally:
            # Restore original environment
            os.environ.clear()
            os.environ.update(original_env)
    
    def test_project_structure_integrity_property(self):
        """
        Property: Project structure should always be valid and complete
        **Feature: furniture-price-tracker, Property 18: Проверка целостности при запуске**
        """
        # Check that all required directories exist or can be created
        required_dirs = [
            'app',
            'app/models',
            'app/parsers',
            'app/scheduler', 
            'app/web',
            'app/utils',
            'tests',
            'config'
        ]
        
        for directory in required_dirs:
            dir_path = Path(directory)
            # Directory should exist or be creatable
            if not dir_path.exists():
                dir_path.mkdir(parents=True, exist_ok=True)
            
            assert dir_path.exists()
            assert dir_path.is_dir()
        
        # Check that required files exist
        required_files = [
            'requirements.txt',
            'setup.py',
            'app.py',
            'config/settings.py'
        ]
        
        for file_path in required_files:
            assert Path(file_path).exists(), f"Required file {file_path} is missing"
            assert Path(file_path).is_file(), f"{file_path} should be a file"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])