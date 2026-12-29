from fastapi import FastAPI

from app.config import Settings
from app.routes.hello import health_router
from app.routes.hello import router as hello_router


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or Settings()
    application = FastAPI(title=app_settings.app_name)
    application.include_router(health_router)
    application.include_router(hello_router, prefix=app_settings.api_v1_prefix)
    return application


app = create_app()
