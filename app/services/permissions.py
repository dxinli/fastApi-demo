from sqlalchemy.orm import Session
from app.repositories.permissions import (
    get_permission, get_permission_by_name, get_permissions, create_permission, update_permission, delete_permission
)
from app.schemas.permissions import PermissionCreate, PermissionUpdate


class PermissionService:
    def __init__(self, db: Session):
        self.db = db

    def get_permission(self, permission_id: int):
        return get_permission(self.db, permission_id=permission_id)

    def get_permission_by_name(self, name: str):
        return get_permission_by_name(self.db, name=name)

    def get_permissions(self, skip: int = 0, limit: int = 100):
        return get_permissions(self.db, skip=skip, limit=limit)

    def create_permission(self, permission: PermissionCreate):
        # 检查权限名是否已存在
        existing_permission = get_permission_by_name(self.db, name=permission.name)
        if existing_permission:
            raise ValueError(f"权限名 '{permission.name}' 已存在")
        return create_permission(self.db, permission=permission)

    def update_permission(self, permission_id: int, permission: PermissionUpdate):
        # 如果更新了权限名，检查新权限名是否已存在
        if permission.name:
            existing_permission = get_permission_by_name(self.db, name=permission.name)
            if existing_permission and existing_permission.id != permission_id:
                raise ValueError(f"权限名 '{permission.name}' 已存在")
        return update_permission(self.db, permission_id=permission_id, permission=permission)

    def delete_permission(self, permission_id: int):
        return delete_permission(self.db, permission_id=permission_id)