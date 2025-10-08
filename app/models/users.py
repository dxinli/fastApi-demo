from sqlalchemy import Boolean, Column, Integer, String
from sqlalchemy.orm import relationship

from ..core.database import Base
from .items import Item
from .roles import user_roles  # 导入用户-角色关联表


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True)
    hashed_password = Column(String(255))
    is_active = Column(Boolean, default=True)

    # 定义关系
    items = relationship("Item", 
                         back_populates="owner")
    # 多对多关系：一个用户可以有多个角色
    roles = relationship("Role", secondary=user_roles, back_populates="users")
