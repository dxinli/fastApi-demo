from sqlalchemy.orm import Session
from ..schemas import users as schemas
from ..repositories import users as user_repo

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def get_user(self, user_id: int):
        return user_repo.get_user(self.db, user_id=user_id)

    def get_user_by_email(self, email: str):
        return user_repo.get_user_by_email(self.db, email=email)

    def get_users(self, skip: int = 0, limit: int = 100):
        return user_repo.get_users(self.db, skip=skip, limit=limit)

    def create_user(self, user: schemas.UserCreate):
        return user_repo.create_user(self.db, user=user)
