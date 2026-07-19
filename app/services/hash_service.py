import hashlib


def gerar_hash(titulo: str, veiculo: str) -> str:

    texto = f"{titulo}|{veiculo}"

    return hashlib.sha256(
        texto.encode("utf-8")
    ).hexdigest()