from sqlalchemy.orm import Session
from app.models.roles import Role, user_roles
from app.models.permissions import role_permissions
from app.schemas.roles import RoleCreate, RoleUpdate


# 角色相关操作
def get_role(db: Session, role_id: int):
    return db.query(Role).filter(Role.id == role_id).first()

def get_role_by_name(db: Session, name: str):
    return db.query(Role).filter(Role.name == name).first()

def get_roles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Role).offset(skip).limit(limit).all()

def create_role(db: Session, role: RoleCreate):
    db_role = Role(name=role.name, description=role.description)
    db.add(db_role)
    db.flush()
    db.refresh(db_role)
    return db_role

def update_role(db: Session, role_id: int, role: RoleUpdate):
    db_role = get_role(db, role_id)
    if db_role:
        update_data = role.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_role, key, value)
        db.flush()
        db.refresh(db_role)
    return db_role

def delete_role(db: Session, role_id: int):
    db_role = get_role(db, role_id)
    if db_role:
        db.delete(db_role)
    return db_role


# 用户-角色关联操作
def add_role_to_user(db: Session, user_id: int, role_id: int):
    # 使用SQLAlchemy的核心API来插入关联记录
    stmt = user_roles.insert().values(user_id=user_id, role_id=role_id)
    db.execute(stmt)
    db.flush()

def remove_role_from_user(db: Session, user_id: int, role_id: int):
    # 使用SQLAlchemy的核心API来删除关联记录
    stmt = user_roles.delete().where(
        (user_roles.c.user_id == user_id) & (user_roles.c.role_id == role_id)
    )
    db.execute(stmt)
    db.flush()


# 角色-权限关联操作
def add_permission_to_role(db: Session, role_id: int, permission_id: int):
    # 使用SQLAlchemy的核心API来插入关联记录
    stmt = role_permissions.insert().values(role_id=role_id, permission_id=permission_id)
    db.execute(stmt)
    db.flush()

def remove_permission_from_role(db: Session, role_id: int, permission_id: int):
    # 使用SQLAlchemy的核心API来删除关联记录
    stmt = role_permissions.delete().where(
        (role_permissions.c.role_id == role_id) & (role_permissions.c.permission_id == permission_id)
    )
    db.execute(stmt)
    db.flush()