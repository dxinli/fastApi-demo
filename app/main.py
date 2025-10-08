from fastapi import FastAPI
from .core.exception_handler import setup_exception_handlers
from .routers import items as items_router, users as users_router, roles as roles_router, permissions as permissions_router

app = FastAPI(
    title="FastAPI Demo Project",
    description="这是一个带有用户和物品模块的FastAPI演示项目。",
    version="1.0.0",
)

# 设置全局异常处理
setup_exception_handlers(app)

app.include_router(users_router.router)
app.include_router(items_router.router)
app.include_router(roles_router.router)
app.include_router(permissions_router.router)

@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}
