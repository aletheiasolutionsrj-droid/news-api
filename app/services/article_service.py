import trafilatura

from app.core.logging import logger


def extrair_artigo(
    url: str
) -> str | None:

    try:

        downloaded = trafilatura.fetch_url(
            url
        )

        if not downloaded:

            logger.warning(
                "Não foi possível baixar artigo"
            )

            return None

        conteudo = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=False,
            include_links=False
        )

        if not conteudo:

            logger.warning(
                "Nenhum conteúdo encontrado no artigo"
            )

            return None

        return conteudo

    except Exception:

        logger.exception(
            "Erro ao extrair artigo"
        )

        return None