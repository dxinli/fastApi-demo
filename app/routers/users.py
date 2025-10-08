from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List

from ..schemas import users as schemas
from ..dependencies import get_user_service
from ..services.users import UserService
from app.core.responses import ResponseModel,success


router = APIRouter(
    prefix="/users",
    tags=["用户管理"],
    responses={404: {"description": "未找到"}},
)

@router.post("/", response_model=ResponseModel[schemas.User], summary="创建新用户")
def create_user(user: schemas.UserCreate, user_service: UserService = Depends(get_user_service)):
    """
    创建用户并将其存储到数据库。

    - **email**: 用户的唯一邮箱。
    - **password**: 用户的密码，将进行哈希处理。
    """
    db_user = user_service.get_user_by_email(email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="邮箱已被注册")
    created_user = user_service.create_user(user=user)
    return success(data=created_user, message="用户创建成功")


@router.get("/", response_model=ResponseModel[List[schemas.User]], summary="读取用户列表")
def read_users(
    skip: int = Query(0, ge=0, description="跳过前N个用户"),
    limit: int = Query(100, ge=1, le=100, description="每页最多返回的用户数量"),
    user_service: UserService = Depends(get_user_service)
):
    """
    分页读取用户列表。
    """
    users = user_service.get_users(skip=skip, limit=limit)
    return success(data=users, message="用户列表获取成功")


@router.get("/{user_id}", response_model=ResponseModel[schemas.User], summary="根据ID读取单个用户")
def read_user(user_id: int, user_service: UserService = Depends(get_user_service)):
    """
    通过用户ID获取单个用户的详细信息。
    """
    db_user = user_service.get_user(user_id=user_id)
    return success(data=db_user, message="用户信息获取成功")
    if db_user is None:
        raise HTTPException(status_code=404, detail="用户未找到")
    return db_user