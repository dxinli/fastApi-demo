from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

from ..schemas import permissions as schemas
from ..dependencies import get_permission_service, get_role_service
from ..services.permissions import PermissionService
from ..services.roles import RoleService
from app.core.responses import ResponseModel,success

router = APIRouter(
    prefix="/permissions",
    tags=["权限管理"],
    responses={404: {"description": "未找到"}},
)

@router.post("/", response_model=ResponseModel[schemas.Permission])
def create_permission(permission: schemas.PermissionCreate, permission_service: PermissionService = Depends(get_permission_service)):
    """
    创建一个新的权限。
    """
    db_permission = permission_service.get_permission_by_name(name=permission.name)
    if db_permission:
        raise HTTPException(status_code=400, detail="权限名称已存在")
    result = permission_service.create_permission(permission=permission)
    return success(data=result, message="权限创建成功")

@router.get("/", response_model=ResponseModel[List[schemas.Permission]])
def read_permissions(
    skip: int = Query(0, ge=0, description="跳过前N个权限"),
    limit: int = Query(100, ge=1, le=100, description="每页最多返回的权限数量"),
    permission_service: PermissionService = Depends(get_permission_service)
):
    """
    分页读取权限列表。
    """
    permissions = permission_service.get_permissions(skip=skip, limit=limit)
    return success(data=permissions, message="权限列表获取成功")

@router.get("/{permission_id}", response_model=ResponseModel[schemas.Permission])
def read_permission(permission_id: int, permission_service: PermissionService = Depends(get_permission_service)):
    """
    根据ID读取特定权限的信息。
    """
    db_permission = permission_service.get_permission(permission_id=permission_id)
    if db_permission is None:
        raise HTTPException(status_code=404, detail="权限未找到")
    return success(data=db_permission, message="权限信息获取成功")

@router.put("/{permission_id}", response_model=ResponseModel[schemas.Permission])
def update_permission(
    permission_id: int,
    permission: schemas.PermissionUpdate,
    permission_service: PermissionService = Depends(get_permission_service)
):
    """
    更新指定权限的信息。
    """
    db_permission = permission_service.update_permission(permission_id=permission_id, permission=permission)
    if db_permission is None:
        raise HTTPException(status_code=404, detail="权限未找到")
    return success(data=db_permission, message="权限更新成功")

@router.delete("/{permission_id}", response_model=ResponseModel[schemas.Permission])
def delete_permission(permission_id: int, permission_service: PermissionService = Depends(get_permission_service)):
    """
    删除指定的权限。
    """
    db_permission = permission_service.delete_permission(permission_id=permission_id)
    if db_permission is None:
        raise HTTPException(status_code=404, detail="权限未找到")
    return success(data=db_permission, message="权限删除成功")

# 角色-权限关联API
@router.post("/roles/{role_id}/permissions/{permission_id}", summary="分配权限给角色")
def assign_permission_to_role(
    role_id: int,
    permission_id: int,
    role_service: RoleService = Depends(get_role_service)
):
    """
    将指定的权限分配给角色。
    
    - **role_id**: 角色ID。
    - **permission_id**: 权限ID。
    """
    try:
        role_service.add_permission_to_role(role_id=role_id, permission_id=permission_id)
        return success(message=f"已将权限 {permission_id} 分配给角色 {role_id}")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/roles/{role_id}/permissions/{permission_id}", summary="从角色移除权限")
def unassign_permission_from_role(
    role_id: int,
    permission_id: int,
    role_service: RoleService = Depends(get_role_service)
):
    """
    从角色中移除指定的权限。
    
    - **role_id**: 角色ID。
    - **permission_id**: 权限ID。
    """
    try:
        role_service.remove_permission_from_role(role_id=role_id, permission_id=permission_id)
        return success(message=f"已从角色 {role_id} 中移除权限 {permission_id}")
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))