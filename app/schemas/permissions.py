from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class PermissionBase(BaseModel):
    """权限基础模型，包含权限的基本信息"""
    name: str = Field(..., description="权限名称，必须唯一")
    description: Optional[str] = Field(None, description="权限的详细描述")


class PermissionCreate(PermissionBase):
    """创建权限时使用的模型"""
    pass


class PermissionUpdate(PermissionBase):
    """更新权限时使用的模型"""
    name: Optional[str] = Field(None, description="权限名称，必须唯一")


class Permission(PermissionBase):
    """权限响应模型，包含权限的完整信息"""
    id: int = Field(..., description="权限ID")

    model_config = ConfigDict(from_attributes=True)