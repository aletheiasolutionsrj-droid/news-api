import time

from urllib.parse import urlparse

from dateutil import parser

from app.core.logging import logger

from app.schemas import (
    BuscarRequest,
    BuscarResponse,
    NoticiaResponse,
)

from app.services.google_news_service import (
    buscar_google_news,
)

from app.services.url_service import (
    resolver_url_google,
)

from app.services.article_service import (
    extrair_artigo,
)

from app.services.hash_service import (
    gerar_hash,
)

from app.services.metrics_service import (
    registrar_noticias,
)

from dateutil.parser import ParserError


def buscar_noticias(
    request: BuscarRequest,
) -> BuscarResponse:

    logger.info(
        "Iniciando busca de notícias",
        extra={
            "consulta": request.consulta,
            "limite": request.limite,
            "resolver_urls": request.resolver_urls,
            "extrair_conteudo": request.extrair_conteudo,
        },
    )

    inicio = time.perf_counter()

    noticias_google = buscar_google_news(
        consulta=request.consulta,
        idioma=request.idioma,
        pais=request.pais,
    )

    logger.info(
        "Google News respondeu",
        extra={
            "consulta": request.consulta,
            "quantidade": len(noticias_google),
        },
    )

    resultado: list[NoticiaResponse] = []

    for noticia in noticias_google[: request.limite]:

        try:

            titulo = noticia.get("titulo")

            url_google = noticia.get("url_google")

            resumo = noticia.get("resumo")

            publicado = noticia.get("data_publicacao")

            url_real = url_google

            if request.resolver_urls:

                url_real = resolver_url_google(
                    url_google
                )

            if not url_real:

                logger.warning(
                    "URL não resolvida",
                    extra={
                        "titulo": titulo,
                    },
                )

                continue

            if "news.google.com" in url_real:

                logger.warning(
                    "URL do Google não foi decodificada",
                    extra={
                        "titulo": titulo,
                        "url_google": url_google,
                    },
                )

                continue

            if not url_real.startswith("http"):

                logger.warning(
                    "URL inválida",
                    extra={
                        "titulo": titulo,
                        "url": url_real,
                    },
                )

                continue

            conteudo = None

            if request.extrair_conteudo:

                conteudo = extrair_artigo(
                    url_real
                )

            veiculo = urlparse(url_real).hostname or ""

            data_publicacao = None

            try:

                if publicado:

                    data_publicacao = parser.parse(
                        publicado
                    )

            except (ParserError, ValueError, TypeError):

                logger.warning(
                    "Erro ao converter data",
                    extra={
                        "titulo": titulo,
                        "data": publicado,
                    },
                )

            resultado.append(

                NoticiaResponse(

                    titulo=titulo,

                    url=url_real,

                    url_google=url_google,

                    resumo=resumo,

                    conteudo=conteudo,

                    veiculo=veiculo,

                    publicado_em=data_publicacao,

                    hash=gerar_hash(
                        titulo,
                        veiculo,
                    ),
                )

            )

        except Exception:

            logger.exception(
                "Erro ao processar notícia",
                extra={
                    "titulo": noticia.get("titulo"),
                },
            )

    tempo = round(

        (time.perf_counter() - inicio)

        * 1000

    )

    logger.info(
        "Busca concluída",
        extra={
            "consulta": request.consulta,
            "retornadas": len(resultado),
            "tempo_ms": tempo,
        },
    )

    registrar_noticias(
        len(resultado),
    )

    return BuscarResponse(

        success=True,

        consulta=request.consulta,

        total=len(resultado),

        execution_time_ms=tempo,

        noticias=resultado,

    )