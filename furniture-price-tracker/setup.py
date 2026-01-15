"""
Setup script for Furniture Price Tracker
"""
from setuptools import setup, find_packages

setup(
    name='furniture-price-tracker',
    version='1.0.0',
    description='Automated furniture price tracking system',
    packages=find_packages(),
    python_requires='>=3.9',
    install_requires=[
        'Flask>=2.3.0',
        'SQLAlchemy>=2.0.0',
        'psycopg2-binary>=2.9.0',
        'alembic>=1.12.0',
        'scrapy>=2.11.0',
        'beautifulsoup4>=4.12.0',
        'selenium>=4.15.0',
        'requests>=2.31.0',
        'lxml>=4.9.0',
        'APScheduler>=3.10.0',
        'pytest>=7.4.0',
        'hypothesis>=6.88.0',
        'python-dotenv>=1.0.0',
        'click>=8.1.0',
    ],
    entry_points={
        'console_scripts': [
            'furniture-tracker=app:create_app',
        ],
    },
)