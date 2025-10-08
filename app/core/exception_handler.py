import logging
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse as JsonResponse
from fastapi.encoders import jsonable_encoder
from starlette.exceptions import HTTPException
from starlette.status import HTTP_422_UNPROCESSABLE_CONTENT,HTTP_500_INTERNAL_SERVER_ERROR,HTTP_400_BAD_REQUEST
from app.core.config import settings
from app.core.responses import fail

# 配置日志
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG if getattr(settings, "ENVIRONMENT", "development") == "development" else logging.ERROR)


class BusinessException(Exception):
    """
    自定义业务异常类
    """
    def __init__(self, message: str, code: int = 400):
        self.message = message
        self.code = code
        super().__init__(self.message)


def setup_exception_handlers(app: FastAPI):

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        """
        捕获 Starlette HTTPException
        """
        logger.debug(f"HTTP异常: {exc.status_code} - {exc.detail}")
        return JsonResponse(content=jsonable_encoder(fail(message=exc.detail, code=exc.status_code)), status_code=exc.status_code)

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        """
        捕获请求体验证错误
        """
        # 从异常中提取更可读的错误信息
        errors = exc.errors()
        error_messages = []
        for error in errors:
            field = "".join(str(loc) for loc in error['loc']) if error.get('loc') else "unknown"
            msg = error['msg'] if error.get('msg') else "unknown"
            error_messages.append(f"字段 '{field}': {msg}")
        
        logger.debug(f"请求验证错误: {', '.join(error_messages)}")
        return JsonResponse(content=jsonable_encoder(fail(message=", ".join(error_messages), code=HTTP_422_UNPROCESSABLE_CONTENT)), status_code=HTTP_422_UNPROCESSABLE_CONTENT)

    @app.exception_handler(BusinessException)
    async def business_exception_handler(request: Request, exc: BusinessException):
        """
        捕获自定义业务异常
        """
        logger.debug(f"业务异常: {exc.code} - {exc.message}")
        return JsonResponse(content=jsonable_encoder(fail(message=exc.message, code=exc.code)), status_code=HTTP_400_BAD_REQUEST)

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        """
        捕获所有其他未处理的异常
        """
        logger.error(f"未处理的异常: {str(exc)}", exc_info=True)
        # 统一返回错误信息
        return JsonResponse(content=jsonable_encoder(fail(message="服务器内部错误", code=HTTP_500_INTERNAL_SERVER_ERROR)), status_code=HTTP_500_INTERNAL_SERVER_ERROR)