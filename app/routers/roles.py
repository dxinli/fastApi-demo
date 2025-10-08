from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

from ..schemas import roles as schemas
from ..dependencies import get_role_service, get_user_service
from ..services.roles import RoleService
from app.core.responses import ResponseModel,success

router = APIRouter(
    prefix="/roles",
    tags=["角色管理"],
    responses={404: {"description": "未找到"}},
)

@router.post("/", response_model=ResponseModel[schemas.Role])
def create_role(role: schemas.RoleCreate, role_service: RoleService = Depends(get_role_service)):
    """
    创建一个新的角色。
    """
    db_role = role_service.get_role_by_name(name=role.name)
    if db_role:
        raise HTTPException(status_code=400, detail="角色名称已存在")
    result = role_service.create_role(role=role)
    return success(data=result, message="角色创建成功")

@router.get("/", response_model=ResponseModel[List[schemas.Role]])
def read_roles(
    skip: int = Query(0, ge=0, description="跳过前N个角色"),
    limit: int = Query(100, ge=1, le=100, description="每页最多返回的角色数量"),
    role_service: RoleService = Depends(get_role_service)
):
    """
    分页读取角色列表。
    """
    roles = role_service.get_roles(skip=skip, limit=limit)
    return success(data=roles, message="角色列表获取成功")

@router.get("/{role_id}", response_model=ResponseModel[schemas.Role])
def read_role(role_id: int, role_service: RoleService = Depends(get_role_service)):
    """
    根据ID读取特定角色的信息。
    """
    db_role = role_service.get_role(role_id=role_id)
    if db_role is None:
        raise HTTPException(status_code=404, detail="角色未找到")
    return success(data=db_role, message="角色信息获取成功")

@router.put("/{role_id}", response_model=ResponseModel[schemas.Role])
def update_role(
    role_id: int,
    role: schemas.RoleUpdate,
    role_service: RoleService = Depends(get_role_service)
):
    """
    更新指定角色的信息。
    """
    db_role = role_service.update_role(role_id=role_id, role=role)
    if db_role is None:
        raise HTTPException(status_code=404, detail="角色未找到")
    return success(data=db_role, message="角色更新成功")

@router.delete("/{role_id}", response_model=ResponseModel[schemas.Role])
def delete_role(role_id: int, role_service: RoleService = Depends(get_role_service)):
    """
    删除指定的角色。
    """
    db_role = role_service.delete_role(role_id=role_id)
    if db_role is None:
        raise HTTPException(status_code=404, detail="角色未找到")
    return success(data=db_role, message="角色删除成功")

# 用户-角色关联API
@router.post("/users/{user_id}/roles/{role_id}", summary="分配角色给用户")
def assign_role_to_user(
    user_id: int,
    role_id: int,
    role_service: RoleService = Depends(get_role_service)
):
    """
    将指定的角色分配给用户。
    
    - **user_id**: 用户ID。
    - **role_id**: 角色ID。
    """
    try:
        role_service.add_role_to_user(user_id=user_id, role_id=role_id)
        return success(message=f"已将角色 {role_id} 分配给用户 {user_id}")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/users/{user_id}/roles/{role_id}", summary="从用户移除角色")
def unassign_role_from_user(
    user_id: int,
    role_id: int,
    role_service: RoleService = Depends(get_role_service)
):
    """
    从用户中移除指定的角色。
    
    - **user_id**: 用户ID。
    - **role_id**: 角色ID。
    """
    try:
        role_service.remove_role_from_user(user_id=user_id, role_id=role_id)
        return success(message=f"已从用户 {user_id} 中移除角色 {role_id}")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))