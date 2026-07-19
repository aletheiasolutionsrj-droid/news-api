from fastapi import APIRouter, Depends

from app.schemas import BuscarRequest
from app.services.news_service import buscar_noticias

from app.core.security import validar_api_key

router = APIRouter(tags=["News"])

@router.post(
    "/buscar",
    summary="Buscar notícias",
    description=(
        "Busca notícias no Google News, resolve a URL real "
        "do artigo e, opcionalmente, extrai o conteúdo da notícia."
    ),
    response_description="Lista de notícias encontradas",
    dependencies=[Depends(validar_api_key)],
)

def buscar(request: BuscarRequest):
    return buscar_noticias(request)