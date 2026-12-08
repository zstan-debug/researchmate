from collections.abc import Awaitable, Callable

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.infrastructure.db.session import check_database
from app.infrastructure.redis.client import check_redis

router = APIRouter(tags=["health"])

CheckFn = Callable[[], Awaitable[None]]

# 每个依赖一个就绪检查；Task 2 加入 Milvus 检查。
CHECKS: dict[str, CheckFn] = {
    "database": check_database,
    "redis": check_redis,
}


@router.get("/health/live")
async def live() -> dict[str, str]:
    return {"status": "alive"}


@router.get("/health/ready")
async def ready() -> JSONResponse:
    results: dict[str, dict[str, str | bool]] = {}
    for name, check in CHECKS.items():
        try:
            await check()
            results[name] = {"ok": True}
        except Exception as exc:  # 报告依赖失败为 not-ready，不吞掉
            results[name] = {"ok": False, "detail": str(exc)}
    healthy = all(bool(r["ok"]) for r in results.values())
    return JSONResponse(
        status_code=200 if healthy else 503,
        content={"status": "ready" if healthy else "not_ready", "checks": results},
    )
