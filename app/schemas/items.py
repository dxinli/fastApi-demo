from pydantic import BaseModel, ConfigDict, Field
from typing import Optional

class ItemBase(BaseModel):
    title: str = Field(..., description="物品标题")
    description: Optional[str] = Field(None, description="物品描述")

class ItemCreate(ItemBase):
    owner_id: int = Field(..., description="物品拥有者ID")

class ItemUpdate(ItemBase):
    title: Optional[str] = Field(None, description="物品标题")
    description: Optional[str] = Field(None, description="物品描述")

class ItemResponse(ItemBase):
    id: int = Field(..., description="物品ID")
    owner_id: int = Field(..., description="物品拥有者ID")

    model_config = ConfigDict(from_attributes=True)