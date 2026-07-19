from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.logging import logger


def register_exception_handlers(
    app: FastAPI,
):

    @app.exception_handler(Exception)
    async def internal_error(
        request: Request,
        exc: Exception,
    ):

        logger.exception(exc)

        return JSONResponse(

            status_code=500,

            content={

                "success": False,

                "error": {

                    "code": "INTERNAL_ERROR",

                    "message": "Erro interno da aplicação."

                }

            },

        )