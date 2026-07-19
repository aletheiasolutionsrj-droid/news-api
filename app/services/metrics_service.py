from datetime import datetime


inicio = datetime.now()

requests = 0

tempo_total_ms = 0

noticias_processadas = 0

def registrar_requisicao(
    tempo_ms: int,
) -> None:

    global requests
    global tempo_total_ms

    requests += 1

    tempo_total_ms += tempo_ms

def registrar_noticias(
    quantidade: int,
) -> None:

    global noticias_processadas

    noticias_processadas += quantidade

def obter_metricas() -> dict:

    tempo_medio = 0

    if requests:

        tempo_medio = round(
            tempo_total_ms / requests
        )

    return {
        "requests": requests,
        "tempo_medio_ms": tempo_medio,
        "noticias_processadas": noticias_processadas,
        "inicio": inicio.isoformat(),
    }

def obter_uptime() -> str:

    delta = datetime.now() - inicio

    segundos = int(delta.total_seconds())

    horas = segundos // 3600

    minutos = (segundos % 3600) // 60

    segundos = segundos % 60

    if horas:

        return f"{horas}h {minutos}m"

    if minutos:

        return f"{minutos}m {segundos}s"

    return f"{segundos}s"