from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.core.database import Base

# 用户-角色关联表
user_roles = Table('user_roles', Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id'), primary_key=True),
    Column('role_id', Integer, ForeignKey('roles.id'), primary_key=True)
)

class Role(Base):
    __tablename__ = "roles"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    description = Column(String(255), nullable=True)
    
    # 多对多关系：一个角色可以有多个用户，一个用户可以有多个角色
    users = relationship("User", secondary=user_roles, back_populates="roles")
    
    # 多对多关系：一个角色可以有多个权限，一个权限可以属于多个角色
    permissions = relationship("Permission", secondary="role_permissions", back_populates="roles")