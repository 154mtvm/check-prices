"""
Database models for Furniture Price Tracker
"""
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .base import Base


class Source(Base):
    """Source model - represents online stores"""
    __tablename__ = 'sources'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    base_url = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    last_parsed_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    products = relationship("Product", back_populates="source")
    categories = relationship("Category", back_populates="source")
    parse_logs = relationship("ParseLog", back_populates="source")


class Category(Base):
    """Category model - represents product categories"""
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    parent_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    source_id = Column(Integer, ForeignKey('sources.id'), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    source = relationship("Source", back_populates="categories")
    parent = relationship("Category", remote_side=[id])
    products = relationship("Product", back_populates="category")


class Product(Base):
    """Product model - represents furniture items"""
    __tablename__ = 'products'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(500), nullable=False)
    article = Column(String(100), nullable=True)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    source_id = Column(Integer, ForeignKey('sources.id'), nullable=False)
    url = Column(Text, nullable=False)
    image_url = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    source = relationship("Source", back_populates="products")
    category = relationship("Category", back_populates="products")
    prices = relationship("Price", back_populates="product")


class Price(Base):
    """Price model - represents price records for products"""
    __tablename__ = 'prices'
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    discount_price = Column(Numeric(10, 2), nullable=True)
    currency = Column(String(3), default='RUB', nullable=False)
    recorded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    product = relationship("Product", back_populates="prices")


class ParseLog(Base):
    """Parse log model - represents parsing session logs"""
    __tablename__ = 'parse_logs'
    
    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey('sources.id'), nullable=False)
    started_at = Column(DateTime(timezone=True), server_default=func.now())
    finished_at = Column(DateTime(timezone=True), nullable=True)
    status = Column(String(20), nullable=False)  # 'running', 'completed', 'failed'
    products_found = Column(Integer, default=0)
    errors_count = Column(Integer, default=0)
    error_details = Column(Text, nullable=True)
    
    # Relationships
    source = relationship("Source", back_populates="parse_logs")