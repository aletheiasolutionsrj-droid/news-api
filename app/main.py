from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.exceptions import (
    generic_exception_handler,
    validation_exception_handler,
)
from app.core.logging import logger

from app.middleware.request import RequestMiddleware

from app.routers.health import router as health_router
from app.routers.news import router as news_router
from app.routers.stats import router as stats_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("API iniciada com sucesso.")
    yield
    logger.info("API finalizada.")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
    lifespan=lifespan,

    docs_url="/docs",

    redoc_url="/redoc",

    openapi_url="/openapi.json",

    contact={
        "name": "News API",
        "url": "https://github.com/aletheiasolutionsrj-droid/news-api",
    },

    license_info={
        "name": "MIT",
    }
)

logger.info(
    "API Key carregada: %s",
    bool(settings.API_KEY),
)

app.add_middleware(RequestMiddleware)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

app.add_exception_handler(
    Exception,
    generic_exception_handler,
)

app.include_router(news_router)
app.include_router(health_router)
app.include_router(stats_router)


@app.get("/")
async def root():
    return JSONResponse(
        {
            "service": settings.APP_NAME,
            "status": "online",
            "version": settings.APP_VERSION,
            "docs": "/docs"
        }
    )