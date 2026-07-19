from app.core.config import settings


def test_buscar_sem_api_key(client):

    response = client.post(
        "/buscar",
        json={
            "consulta": "Python",
        },
    )

    assert response.status_code == 401


def test_buscar_body_invalido(client):

    response = client.post(
        "/buscar",
        headers={
            "X-API-Key": settings.API_KEY,
        },
        json={},
    )

    assert response.status_code == 422