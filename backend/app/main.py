from fastapi import FastAPI

from app.api.routes import health
from app.core.config import get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import setup_logging


def create_app() -> FastAPI:
    app = FastAPI(
        title=get_settings().app_name,
        version="0.1.0",
        openapi_url="/api/v1/openapi.json",
        docs_url="/api/v1/docs",
    )
    register_exception_handlers(app)
    app.include_router(health.router, prefix="/api/v1")
    return app


setup_logging()
app = create_app()
