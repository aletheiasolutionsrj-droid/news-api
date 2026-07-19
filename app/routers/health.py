from fastapi import APIRouter

from app.core.config import settings

from app.services.metrics_service import (
    obter_metricas,
    obter_uptime,
)

router = APIRouter(tags=["Health"])


@router.get("/health")
def health():

    metricas = obter_metricas()

    return {

        "status": "ok",

        "version": settings.APP_VERSION,

        "environment": settings.ENV,

        "uptime": obter_uptime(),

        "google_news": "unknown",

        "requests": metricas["requests"],

        "tempo_medio_ms": metricas["tempo_medio_ms"],

    }