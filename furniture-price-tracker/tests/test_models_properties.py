"""
Property-based tests for data models
**Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
"""
import pytest
from hypothesis import given, strategies as st, settings
from decimal import Decimal
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.models.base import Base
from app.models.models import Source, Category, Product, Price, ParseLog
from app.models.crud import SourceCRUD, CategoryCRUD, ProductCRUD, PriceCRUD, ParseLogCRUD


# Test database setup
TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DATABASE_URL)
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture
def db_session():
    """Create test database session"""
    Base.metadata.create_all(bind=test_engine)
    session = TestSessionLocal()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=test_engine)


# Hypothesis strategies for generating test data
source_name_strategy = st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Pc')))
url_strategy = st.text(min_size=10, max_size=255).map(lambda x: f"https://example.com/{x}")
product_name_strategy = st.text(min_size=1, max_size=500, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Pc', 'Zs')))
article_strategy = st.text(min_size=1, max_size=100, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd')))
category_name_strategy = st.text(min_size=1, max_size=200, alphabet=st.characters(whitelist_categories=('Lu', 'Ll', 'Nd', 'Pc', 'Zs')))
price_strategy = st.decimals(min_value=Decimal('0.01'), max_value=Decimal('999999.99'), places=2)
currency_strategy = st.sampled_from(['RUB', 'USD', 'EUR'])
status_strategy = st.sampled_from(['running', 'completed', 'failed'])


class TestDataIntegrityProperties:
    """Property-based tests for data integrity"""
    
    @given(
        name=source_name_strategy,
        base_url=url_strategy,
        is_active=st.booleans()
    )
    @settings(max_examples=100)
    def test_source_creation_integrity(self, db_session, name, base_url, is_active):
        """
        **Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
        **Validates: Requirements 4.1**
        
        For any valid source data, creating and retrieving should preserve all fields
        """
        # Create source
        source = SourceCRUD.create(db_session, name=name, base_url=base_url, is_active=is_active)
        
        # Verify integrity
        assert source.id is not None
        assert source.name == name
        assert source.base_url == base_url
        assert source.is_active == is_active
        assert source.created_at is not None
        assert source.updated_at is not None
        
        # Retrieve and verify
        retrieved_source = SourceCRUD.get_by_id(db_session, source.id)
        assert retrieved_source is not None
        assert retrieved_source.name == name
        assert retrieved_source.base_url == base_url
        assert retrieved_source.is_active == is_active
    
    @given(
        category_name=category_name_strategy,
        source_name=source_name_strategy,
        source_url=url_strategy
    )
    @settings(max_examples=100)
    def test_category_creation_integrity(self, db_session, category_name, source_name, source_url):
        """
        **Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
        **Validates: Requirements 4.1**
        
        For any valid category data, creating and retrieving should preserve all fields
        """
        # Create source first
        source = SourceCRUD.create(db_session, name=source_name, base_url=source_url)
        
        # Create category
        category = CategoryCRUD.create(db_session, name=category_name, source_id=source.id)
        
        # Verify integrity
        assert category.id is not None
        assert category.name == category_name
        assert category.source_id == source.id
        assert category.created_at is not None
        
        # Retrieve and verify
        retrieved_category = CategoryCRUD.get_by_id(db_session, category.id)
        assert retrieved_category is not None
        assert retrieved_category.name == category_name
        assert retrieved_category.source_id == source.id
    
    @given(
        product_name=product_name_strategy,
        article=article_strategy,
        source_name=source_name_strategy,
        source_url=url_strategy,
        product_url=url_strategy
    )
    @settings(max_examples=100)
    def test_product_creation_integrity(self, db_session, product_name, article, source_name, source_url, product_url):
        """
        **Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
        **Validates: Requirements 4.1**
        
        For any valid product data, creating and retrieving should preserve all fields
        """
        # Create source first
        source = SourceCRUD.create(db_session, name=source_name, base_url=source_url)
        
        # Create product
        product = ProductCRUD.create(
            db_session, 
            name=product_name, 
            source_id=source.id, 
            url=product_url,
            article=article
        )
        
        # Verify integrity
        assert product.id is not None
        assert product.name == product_name
        assert product.article == article
        assert product.source_id == source.id
        assert product.url == product_url
        assert product.created_at is not None
        assert product.updated_at is not None
        
        # Retrieve and verify
        retrieved_product = ProductCRUD.get_by_id(db_session, product.id)
        assert retrieved_product is not None
        assert retrieved_product.name == product_name
        assert retrieved_product.article == article
        assert retrieved_product.source_id == source.id
        assert retrieved_product.url == product_url
    
    @given(
        price=price_strategy,
        discount_price=st.one_of(st.none(), price_strategy),
        currency=currency_strategy,
        product_name=product_name_strategy,
        source_name=source_name_strategy,
        source_url=url_strategy,
        product_url=url_strategy
    )
    @settings(max_examples=100)
    def test_price_creation_integrity(self, db_session, price, discount_price, currency, 
                                    product_name, source_name, source_url, product_url):
        """
        **Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
        **Validates: Requirements 4.1**
        
        For any valid price data, creating and retrieving should preserve all fields
        """
        # Create source and product first
        source = SourceCRUD.create(db_session, name=source_name, base_url=source_url)
        product = ProductCRUD.create(db_session, name=product_name, source_id=source.id, url=product_url)
        
        # Create price
        price_record = PriceCRUD.create(
            db_session, 
            product_id=product.id, 
            price=price,
            discount_price=discount_price,
            currency=currency
        )
        
        # Verify integrity
        assert price_record.id is not None
        assert price_record.product_id == product.id
        assert price_record.price == price
        assert price_record.discount_price == discount_price
        assert price_record.currency == currency
        assert price_record.recorded_at is not None
        
        # Retrieve and verify
        retrieved_prices = PriceCRUD.get_by_product(db_session, product.id)
        assert len(retrieved_prices) == 1
        retrieved_price = retrieved_prices[0]
        assert retrieved_price.price == price
        assert retrieved_price.discount_price == discount_price
        assert retrieved_price.currency == currency
    
    @given(
        status=status_strategy,
        products_found=st.integers(min_value=0, max_value=10000),
        errors_count=st.integers(min_value=0, max_value=100),
        source_name=source_name_strategy,
        source_url=url_strategy
    )
    @settings(max_examples=100)
    def test_parse_log_creation_integrity(self, db_session, status, products_found, errors_count,
                                        source_name, source_url):
        """
        **Feature: furniture-price-tracker, Property 14: Целостность сохранения данных**
        **Validates: Requirements 4.1**
        
        For any valid parse log data, creating and retrieving should preserve all fields
        """
        # Create source first
        source = SourceCRUD.create(db_session, name=source_name, base_url=source_url)
        
        # Create parse log
        log = ParseLogCRUD.create(db_session, source_id=source.id, status=status)
        
        # Update with additional data
        updated_log = ParseLogCRUD.update(
            db_session, 
            log.id,
            products_found=products_found,
            errors_count=errors_count,
            finished_at=datetime.now()
        )
        
        # Verify integrity
        assert updated_log.id is not None
        assert updated_log.source_id == source.id
        assert updated_log.status == status
        assert updated_log.products_found == products_found
        assert updated_log.errors_count == errors_count
        assert updated_log.started_at is not None
        assert updated_log.finished_at is not None
        
        # Retrieve and verify
        retrieved_logs = ParseLogCRUD.get_by_source(db_session, source.id)
        assert len(retrieved_logs) == 1
        retrieved_log = retrieved_logs[0]
        assert retrieved_log.status == status
        assert retrieved_log.products_found == products_found
        assert retrieved_log.errors_count == errors_count