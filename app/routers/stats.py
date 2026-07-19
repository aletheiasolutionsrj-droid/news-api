from fastapi import APIRouter

from app.services.metrics_service import (
    obter_metricas,
)

router = APIRouter(
    tags=["Stats"],
)


@router.get("/stats")
def stats():

    return obter_metricas()