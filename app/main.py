from fastapi import FastAPI
from app.core.logging import configure_logging
from app.core.config import settings
from app.api.routes import router


def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(title=settings.app_name)

    app.include_router(router)

    @app.get("/health", tags=["health"])
    def health() -> dict:
        return {"status": "ok"}

    return app


app = create_app()
