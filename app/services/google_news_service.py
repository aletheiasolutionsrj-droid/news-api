from urllib.parse import quote_plus

from app.utils.html import limpar_html

import feedparser

from app.core.logging import logger

GOOGLE_RSS = (
    "https://news.google.com/rss/search?"
    "q={query}"
    "&hl={hl}"
    "&gl={gl}"
    "&ceid={ceid}"
)

CEID_MAP = {
    ("pt-BR", "BR"): "BR:pt-419",
    ("en-US", "US"): "US:en",
    ("es-ES", "ES"): "ES:es",
}


def montar_url(
    consulta: str,
    idioma: str = "pt-BR",
    pais: str = "BR"
) -> str:

    ceid = CEID_MAP.get(
        (idioma, pais),
        "BR:pt-419"
    )

    return GOOGLE_RSS.format(
        query=quote_plus(consulta),
        hl=idioma,
        gl=pais,
        ceid=ceid
    )


def buscar_google_news(
    consulta: str,
    idioma: str = "pt-BR",
    pais: str = "BR",
) -> list[dict]:

    url = montar_url(
        consulta,
        idioma,
        pais
    )

    try:
        feed = feedparser.parse(url)

        noticias = []

        for item in feed.entries:

            noticias.append(
                {
                    "titulo": item.get("title"),
                    "url_google": item.get("link"),
                    "resumo": limpar_html(
                        item.get("summary")
                    ),
                    "data_publicacao": item.get("published"),
                }
            )

        return noticias

    except Exception:
        logger.exception(
            "Erro ao consultar Google News"
        )
        raise