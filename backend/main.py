from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from routers import chat, cluster
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="运维智能体后端", version="1.0")

# 允许跨域（前端开发）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 统一 API 前缀
api_router = APIRouter(prefix="/api")
api_router.include_router(cluster.router)   # cluster 路由前缀为 /cluster
api_router.include_router(chat.router)      # chat 路由前缀为 /chat
app.include_router(api_router)

@app.get("/")
async def root():
    return {"message": "运维智能体后端运行中"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
