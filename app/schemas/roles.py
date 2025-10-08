from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional
from .users import User
from .permissions import Permission


class RoleBase(BaseModel):
    """角色基础模型，包含角色的基本信息"""
    name: str = Field(..., description="角色名称，必须唯一")
    description: Optional[str] = Field(None, description="角色的详细描述")


class RoleCreate(RoleBase):
    """创建角色时使用的模型"""
    pass


class RoleUpdate(RoleBase):
    """更新角色时使用的模型"""
    name: Optional[str] = Field(None, description="角色名称，必须唯一")


class Role(RoleBase):
    """角色响应模型，包含角色的完整信息"""
    id: int = Field(..., description="角色ID")
    permissions: List[Permission] = Field([], description="角色拥有的权限列表")

    model_config = ConfigDict(from_attributes=True)


class RoleWithUsers(Role):
    """带用户信息的角色模型，包含角色及拥有该角色的用户列表"""
    users: List[User] = Field([], description="拥有该角色的用户列表")