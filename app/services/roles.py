from sqlalchemy.orm import Session
from app.repositories.roles import (
    get_role, get_role_by_name, get_roles, create_role, update_role, delete_role,
    add_role_to_user, remove_role_from_user,
    add_permission_to_role, remove_permission_from_role
)
from app.repositories.permissions import get_permission
from app.schemas.roles import RoleCreate, RoleUpdate, Role


class RoleService:
    def __init__(self, db: Session):
        self.db = db

    def get_role(self, role_id: int):
        db_role = get_role(self.db, role_id=role_id)
        if db_role:
            # 将ORM对象转换为Pydantic模型
            return Role.model_validate(db_role)
        return None

    def get_role_by_name(self, name: str):
        return get_role_by_name(self.db, name=name)

    def get_roles(self, skip: int = 0, limit: int = 100):
        db_roles = get_roles(self.db, skip=skip, limit=limit)
        # 将ORM对象列表转换为Pydantic模型列表
        return [Role.model_validate(role) for role in db_roles]

    def create_role(self, role: RoleCreate):
        # 检查角色名是否已存在
        existing_role = get_role_by_name(self.db, name=role.name)
        if existing_role:
            raise ValueError(f"角色名 '{role.name}' 已存在")
        db_role = create_role(self.db, role=role)
        # 将新创建的ORM对象转换为Pydantic模型
        return Role.model_validate(db_role)

    def update_role(self, role_id: int, role: RoleUpdate):
        # 如果更新了角色名，检查新角色名是否已存在
        if role.name:
            existing_role = get_role_by_name(self.db, name=role.name)
            if existing_role and existing_role.id != role_id:
                raise ValueError(f"角色名 '{role.name}' 已存在")
        db_role = update_role(self.db, role_id=role_id, role=role)
        if db_role:
            # 将更新后的ORM对象转换为Pydantic模型
            return Role.model_validate(db_role)
        return None

    def delete_role(self, role_id: int):
        db_role = delete_role(self.db, role_id=role_id)
        if db_role:
            # 将删除的ORM对象转换为Pydantic模型
            return Role.model_validate(db_role)
        return None

    def add_role_to_user(self, user_id: int, role_id: int):
        # 检查角色是否存在
        db_role = get_role(self.db, role_id)
        if db_role is None:
            raise ValueError(f"角色ID {role_id} 不存在")
        add_role_to_user(self.db, user_id=user_id, role_id=role_id)

    def remove_role_from_user(self, user_id: int, role_id: int):
        # 检查角色是否存在
        db_role = get_role(self.db, role_id)
        if db_role is None:
            raise ValueError(f"角色ID {role_id} 不存在")
        remove_role_from_user(self.db, user_id=user_id, role_id=role_id)

    def add_permission_to_role(self, role_id: int, permission_id: int):
        # 检查角色和权限是否存在
        db_role = get_role(self.db, role_id)
        if db_role is None:
            raise ValueError(f"角色ID {role_id} 不存在")
        
        db_permission = get_permission(self.db, permission_id)
        if db_permission is None:
            raise ValueError(f"权限ID {permission_id} 不存在")
        
        add_permission_to_role(self.db, role_id=role_id, permission_id=permission_id)

    def remove_permission_from_role(self, role_id: int, permission_id: int):
        # 检查角色和权限是否存在
        db_role = get_role(self.db, role_id)
        if db_role is None:
            raise ValueError(f"角色ID {role_id} 不存在")
        
        db_permission = get_permission(self.db, permission_id)
        if db_permission is None:
            raise ValueError(f"权限ID {permission_id} 不存在")
        
        remove_permission_from_role(self.db, role_id=role_id, permission_id=permission_id)