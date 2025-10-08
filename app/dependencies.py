import logging
from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from .core.database import SessionLocal
from .services.users import UserService
from .services.items import ItemService
from .services.roles import RoleService
from .services.permissions import PermissionService

# 配置日志
logger = logging.getLogger(__name__)

async def get_token_header(x_token: str = Header(...)):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")

async def get_query_token(token: str):
    if token != "jessica":
        raise HTTPException(status_code=400, detail="No Jessica token provided")

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"数据库事务失败: {str(e)}", exc_info=True)
        raise
    finally:
        db.close()

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(db)


def get_item_service(db: Session = Depends(get_db)) -> ItemService:
    return ItemService(db)

def get_role_service(db: Session = Depends(get_db)) -> RoleService:
    return RoleService(db)

def get_permission_service(db: Session = Depends(get_db)) -> PermissionService:
    return PermissionService(db)
