from googlenewsdecoder import gnewsdecoder

from app.core.logging import logger


def resolver_url_google(
    url_google: str
) -> str:

    try:

        resultado = gnewsdecoder(
            url_google
        )

        if resultado.get("status"):

            return resultado.get(
                "decoded_url"
            )

        logger.warning(
            "Não foi possível resolver URL do Google News"
        )

        return url_google

    except Exception:

        logger.exception(
            "Erro ao resolver URL do Google News"
        )

        return url_google