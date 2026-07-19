from pydantic import BaseModel, Field
from datetime import datetime


class BuscarRequest(BaseModel):

    consulta: str = Field(
        ...,
        description="Consulta enviada ao Google News"
    )

    limite: int = Field(
        default=20,
        ge=1,
        le=100
    )

    resolver_urls: bool = True

    extrair_conteudo: bool = True

    idioma: str = "pt-BR"

    pais: str = "BR"

class NoticiaResponse(BaseModel):

    titulo: str

    url: str

    url_google: str

    resumo: str | None = None

    conteudo: str | None = None

    veiculo: str | None = None

    publicado_em: datetime | None = None

    hash: str

class BuscarResponse(BaseModel):

    success: bool

    consulta: str

    total: int

    execution_time_ms: int | None = None

    noticias: list[NoticiaResponse]