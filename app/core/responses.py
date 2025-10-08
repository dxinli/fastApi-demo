from typing import TypeVar, Generic, Optional
from pydantic import BaseModel, Field

T = TypeVar('T')

class ResponseModel(BaseModel, Generic[T]):
    """
    统一响应模型
    """
    code: int = Field(200, description="状态码")
    message: str = Field("Success", description="响应消息")
    data: Optional[T] = None

def success(data: Optional[T] = None, message: str = "Success", status_code: int = 200) -> ResponseModel:
    """
    成功响应
    """
    return ResponseModel(
        code=status_code,
        message=message,
        data=data,
    )

def fail(message: str, code: int = 500) -> ResponseModel:
    """
    失败响应
    """
    return ResponseModel(
        code=code,
        message=message,
        data=None,
    )