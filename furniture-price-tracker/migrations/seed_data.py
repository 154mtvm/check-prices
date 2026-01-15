"""
Seed initial data for the database
"""
from app.models.base import SessionLocal
from app.models.crud import SourceCRUD, CategoryCRUD


def seed_sources():
    """Create initial sources"""
    db = SessionLocal()
    try:
        # Check if sources already exist
        existing_sources = SourceCRUD.get_all(db)
        if existing_sources:
            print("Sources already exist, skipping seed...")
            return
        
        # Create sources
        sources_data = [
            {"name": "Wildberries", "base_url": "https://www.wildberries.ru"},
            {"name": "Ozon", "base_url": "https://www.ozon.ru"},
            {"name": "IKEA", "base_url": "https://www.ikea.com/ru/ru"},
            {"name": "Leroy Merlin", "base_url": "https://leroymerlin.ru"},
            {"name": "Hoff", "base_url": "https://www.hoff.ru"}
        ]
        
        for source_data in sources_data:
            source = SourceCRUD.create(db, **source_data)
            print(f"Created source: {source.name}")
            
        print("Sources seeded successfully!")
        
    finally:
        db.close()


def seed_categories():
    """Create initial categories"""
    db = SessionLocal()
    try:
        # Get sources
        sources = SourceCRUD.get_all(db)
        if not sources:
            print("No sources found, please seed sources first")
            return
            
        # Basic furniture categories
        categories = [
            "Мебель для спальни",
            "Мебель для гостиной", 
            "Кухонная мебель",
            "Офисная мебель",
            "Детская мебель",
            "Мебель для ванной",
            "Садовая мебель"
        ]
        
        for source in sources:
            for category_name in categories:
                CategoryCRUD.create(db, name=category_name, source_id=source.id)
                print(f"Created category '{category_name}' for {source.name}")
                
        print("Categories seeded successfully!")
        
    finally:
        db.close()


if __name__ == "__main__":
    seed_sources()
    seed_categories()