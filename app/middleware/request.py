import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.core.logging import logger

from app.services.metrics_service import (
    registrar_requisicao,
)


class RequestMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request: Request,
        call_next,
    ) -> Response:

        request_id = str(uuid.uuid4())[:8]

        inicio = time.perf_counter()

        logger.info(
            "[%s] %s %s",
            request_id,
            request.method,
            request.url.path,
        )

        response = await call_next(request)

        tempo = round(
            (time.perf_counter() - inicio) * 1000
        )

        registrar_requisicao(
            tempo_ms=tempo,
        )

        response.headers["X-Request-ID"] = request_id

        response.headers["X-Execution-Time"] = f"{tempo} ms"

        logger.info(
            "[%s] %s %s | %s | %s ms | %s",
            request_id,
            request.method,
            request.url.path,
            response.status_code,
            tempo,
            request.client.host if request.client else "-",
        )

        return response