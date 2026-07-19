from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class BuscarRequest(BaseModel):

    consulta: str = Field(
        ...,
        description="Palavra-chave utilizada na busca.",
        example="Inteligência Artificial",
    )

    limite: int = Field(
        default=10,
        ge=1,
        le=100,
        description="Quantidade máxima de notícias retornadas.",
        example=10,
    )

    idioma: str = Field(
        default="pt-BR",
        description="Idioma utilizado na pesquisa.",
        example="pt-BR",
    )

    pais: str = Field(
        default="BR",
        description="País utilizado na pesquisa.",
        example="BR",
    )

    resolver_urls: bool = Field(
        default=True,
        description="Resolve a URL real da notícia.",
        example=True,
    )

    extrair_conteudo: bool = Field(
        default=False,
        description="Extrai o conteúdo completo do artigo.",
        example=False,
    )


class NoticiaResponse(BaseModel):

    titulo: str = Field(
        description="Título da notícia.",
        example="OpenAI lança novo modelo de IA.",
    )

    url: str = Field(
        description="URL real da notícia.",
        example="https://exemplo.com/noticia",
    )

    url_google: str = Field(
        description="URL original do Google News.",
        example="https://news.google.com/...",
    )

    resumo: Optional[str] = Field(
        default=None,
        description="Resumo fornecido pelo Google News.",
        example="A OpenAI apresentou um novo modelo...",
    )

    conteudo: Optional[str] = Field(
        default=None,
        description="Conteúdo completo extraído do artigo, quando solicitado.",
        example="Texto completo da notícia...",
    )

    veiculo: str = Field(
        description="Domínio do veículo de comunicação.",
        example="g1.globo.com",
    )

    publicado_em: Optional[datetime] = Field(
        default=None,
        description="Data e hora de publicação da notícia.",
    )

    hash: str = Field(
        description="Hash único utilizado para identificar a notícia.",
        example="8d0b41d0d8d8d4d3...",
    )


class BuscarResponse(BaseModel):

    success: bool = Field(
        description="Indica se a consulta foi executada com sucesso.",
        example=True,
    )

    consulta: str = Field(
        description="Consulta utilizada na busca.",
        example="Inteligência Artificial",
    )

    total: int = Field(
        description="Quantidade de notícias retornadas.",
        example=10,
    )

    execution_time_ms: int = Field(
        description="Tempo total da busca em milissegundos.",
        example=4285,
    )

    noticias: list[NoticiaResponse] = Field(
        description="Lista de notícias encontradas.",
    )