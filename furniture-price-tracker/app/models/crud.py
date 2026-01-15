"""
CRUD operations for database models
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc
from decimal import Decimal
from datetime import datetime

from .models import Source, Category, Product, Price, ParseLog


class SourceCRUD:
    """CRUD operations for Source model"""
    
    @staticmethod
    def create(db: Session, name: str, base_url: str, is_active: bool = True) -> Source:
        """Create a new source"""
        source = Source(name=name, base_url=base_url, is_active=is_active)
        db.add(source)
        db.commit()
        db.refresh(source)
        return source
    
    @staticmethod
    def get_by_id(db: Session, source_id: int) -> Optional[Source]:
        """Get source by ID"""
        return db.query(Source).filter(Source.id == source_id).first()
    
    @staticmethod
    def get_by_name(db: Session, name: str) -> Optional[Source]:
        """Get source by name"""
        return db.query(Source).filter(Source.name == name).first()
    
    @staticmethod
    def get_all(db: Session) -> List[Source]:
        """Get all sources"""
        return db.query(Source).all()
    
    @staticmethod
    def get_active(db: Session) -> List[Source]:
        """Get all active sources"""
        return db.query(Source).filter(Source.is_active == True).all()
    
    @staticmethod
    def update_last_parsed(db: Session, source_id: int, parsed_at: datetime) -> Optional[Source]:
        """Update last parsed timestamp"""
        source = db.query(Source).filter(Source.id == source_id).first()
        if source:
            source.last_parsed_at = parsed_at
            db.commit()
            db.refresh(source)
        return source
    
    @staticmethod
    def delete(db: Session, source_id: int) -> bool:
        """Delete source"""
        source = db.query(Source).filter(Source.id == source_id).first()
        if source:
            db.delete(source)
            db.commit()
            return True
        return False


class CategoryCRUD:
    """CRUD operations for Category model"""
    
    @staticmethod
    def create(db: Session, name: str, source_id: int, parent_id: Optional[int] = None) -> Category:
        """Create a new category"""
        category = Category(name=name, source_id=source_id, parent_id=parent_id)
        db.add(category)
        db.commit()
        db.refresh(category)
        return category
    
    @staticmethod
    def get_by_id(db: Session, category_id: int) -> Optional[Category]:
        """Get category by ID"""
        return db.query(Category).filter(Category.id == category_id).first()
    
    @staticmethod
    def get_by_source(db: Session, source_id: int) -> List[Category]:
        """Get categories by source"""
        return db.query(Category).filter(Category.source_id == source_id).all()
    
    @staticmethod
    def get_all(db: Session) -> List[Category]:
        """Get all categories"""
        return db.query(Category).all()


class ProductCRUD:
    """CRUD operations for Product model"""
    
    @staticmethod
    def create(db: Session, name: str, source_id: int, url: str, 
               article: Optional[str] = None, category_id: Optional[int] = None, 
               image_url: Optional[str] = None) -> Product:
        """Create a new product"""
        product = Product(
            name=name,
            source_id=source_id,
            url=url,
            article=article,
            category_id=category_id,
            image_url=image_url
        )
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
    
    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Optional[Product]:
        """Get product by ID"""
        return db.query(Product).filter(Product.id == product_id).first()
    
    @staticmethod
    def get_by_article_and_source(db: Session, article: str, source_id: int) -> Optional[Product]:
        """Get product by article and source (for deduplication)"""
        return db.query(Product).filter(
            Product.article == article,
            Product.source_id == source_id
        ).first()
    
    @staticmethod
    def get_by_source(db: Session, source_id: int) -> List[Product]:
        """Get products by source"""
        return db.query(Product).filter(Product.source_id == source_id).all()
    
    @staticmethod
    def get_by_category(db: Session, category_id: int) -> List[Product]:
        """Get products by category"""
        return db.query(Product).filter(Product.category_id == category_id).all()
    
    @staticmethod
    def search_by_name(db: Session, search_term: str) -> List[Product]:
        """Search products by name"""
        return db.query(Product).filter(
            Product.name.ilike(f'%{search_term}%')
        ).all()
    
    @staticmethod
    def get_all(db: Session, limit: Optional[int] = None) -> List[Product]:
        """Get all products with optional limit"""
        query = db.query(Product)
        if limit:
            query = query.limit(limit)
        return query.all()
    
    @staticmethod
    def update(db: Session, product_id: int, **kwargs) -> Optional[Product]:
        """Update product"""
        product = db.query(Product).filter(Product.id == product_id).first()
        if product:
            for key, value in kwargs.items():
                if hasattr(product, key):
                    setattr(product, key, value)
            db.commit()
            db.refresh(product)
        return product


class PriceCRUD:
    """CRUD operations for Price model"""
    
    @staticmethod
    def create(db: Session, product_id: int, price: Decimal, 
               discount_price: Optional[Decimal] = None, currency: str = 'RUB') -> Price:
        """Create a new price record"""
        price_record = Price(
            product_id=product_id,
            price=price,
            discount_price=discount_price,
            currency=currency
        )
        db.add(price_record)
        db.commit()
        db.refresh(price_record)
        return price_record
    
    @staticmethod
    def get_by_product(db: Session, product_id: int) -> List[Price]:
        """Get all prices for a product"""
        return db.query(Price).filter(
            Price.product_id == product_id
        ).order_by(desc(Price.recorded_at)).all()
    
    @staticmethod
    def get_latest_by_product(db: Session, product_id: int) -> Optional[Price]:
        """Get latest price for a product"""
        return db.query(Price).filter(
            Price.product_id == product_id
        ).order_by(desc(Price.recorded_at)).first()


class ParseLogCRUD:
    """CRUD operations for ParseLog model"""
    
    @staticmethod
    def create(db: Session, source_id: int, status: str = 'running') -> ParseLog:
        """Create a new parse log"""
        log = ParseLog(source_id=source_id, status=status)
        db.add(log)
        db.commit()
        db.refresh(log)
        return log
    
    @staticmethod
    def update(db: Session, log_id: int, **kwargs) -> Optional[ParseLog]:
        """Update parse log"""
        log = db.query(ParseLog).filter(ParseLog.id == log_id).first()
        if log:
            for key, value in kwargs.items():
                if hasattr(log, key):
                    setattr(log, key, value)
            db.commit()
            db.refresh(log)
        return log
    
    @staticmethod
    def get_by_source(db: Session, source_id: int, limit: int = 10) -> List[ParseLog]:
        """Get parse logs by source"""
        return db.query(ParseLog).filter(
            ParseLog.source_id == source_id
        ).order_by(desc(ParseLog.started_at)).limit(limit).all()
    
    @staticmethod
    def get_latest_by_source(db: Session, source_id: int) -> Optional[ParseLog]:
        """Get latest parse log by source"""
        return db.query(ParseLog).filter(
            ParseLog.source_id == source_id
        ).order_by(desc(ParseLog.started_at)).first()