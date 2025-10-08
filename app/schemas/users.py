from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import List
from .items import ItemResponse as Item


class UserBase(BaseModel):
    """用户基础模型，包含用户的基本信息"""
    email: EmailStr = Field(..., description="用户邮箱，必须唯一")


class UserCreate(UserBase):
    """创建用户时使用的模型"""
    password: str = Field(..., min_length=8, description="用户密码 (最小长度 8)")


class User(UserBase):
    """用户响应模型，包含用户的完整信息"""
    id: int = Field(..., description="用户ID")
    is_active: bool = Field(..., description="账户是否激活")
    items: List[Item] = Field([], description="用户拥有的物品列表")

    model_config = ConfigDict(from_attributes=True)
