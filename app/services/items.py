from sqlalchemy.orm import Session
from ..schemas import items as schemas
from ..repositories import items as item_repo

class ItemService:
    def __init__(self, db: Session):
        self.db = db

    def get_items(self, skip: int = 0, limit: int = 100):
        return item_repo.get_items(self.db, skip=skip, limit=limit)
    
    def get_item(self, item_id: int):
        return item_repo.get_item(self.db, item_id=item_id)
    
    def create_item(self, item: schemas.ItemCreate):
        return item_repo.create_item(self.db, item=item)
    
    def update_item(self, item_id: int, item: schemas.ItemUpdate):
        return item_repo.update_item(self.db, item_id=item_id, item=item)
    
    def delete_item(self, item_id: int):
        return item_repo.delete_item(self.db, item_id=item_id)
