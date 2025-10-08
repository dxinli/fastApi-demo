from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List

from app.core.responses import ResponseModel,success
from ..schemas import items as schemas
from ..dependencies import get_item_service
from ..services.items import ItemService

router = APIRouter(
    prefix="/items",
    tags=["物品管理"],
    responses={404: {"description": "未找到"}},
)

@router.post("/", response_model=ResponseModel[schemas.ItemResponse])
def create_item(item: schemas.ItemCreate, item_service: ItemService = Depends(get_item_service)):
    """
    创建一个新的物品。
    """
    result = item_service.create_item(item=item)
    return success(data=result, message="物品创建成功")

@router.get("/", response_model=ResponseModel[List[schemas.ItemResponse]])
def read_items(
    skip: int = Query(0, ge=0, description="跳过前N个物品"),
    limit: int = Query(100, ge=1, le=100, description="每页最多返回的物品数量"),
    item_service: ItemService = Depends(get_item_service)
):
    """
    分页读取物品列表。
    """
    items = item_service.get_items(skip=skip, limit=limit)
    return success(data=items, message="物品列表获取成功")

@router.get("/{item_id}", response_model=ResponseModel[schemas.ItemResponse])
def read_item(item_id: int, item_service: ItemService = Depends(get_item_service)):
    """
    根据ID读取特定物品的信息。
    """
    db_item = item_service.get_item(item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="物品未找到")
    return success(data=db_item, message="物品信息获取成功")

@router.put("/{item_id}", response_model=ResponseModel[schemas.ItemResponse])
def update_item(
    item_id: int,
    item: schemas.ItemUpdate,
    item_service: ItemService = Depends(get_item_service)
):
    """
    更新指定物品的信息。
    """
    db_item = item_service.update_item(item_id=item_id, item=item)
    if db_item is None:
        raise HTTPException(status_code=404, detail="物品未找到")
    return success(data=db_item, message="物品更新成功")

@router.delete("/{item_id}", response_model=ResponseModel[schemas.ItemResponse])
def delete_item(item_id: int, item_service: ItemService = Depends(get_item_service)):
    """
    删除指定的物品。
    """
    db_item = item_service.delete_item(item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="物品未找到")
    return success(data=db_item, message="物品删除成功")