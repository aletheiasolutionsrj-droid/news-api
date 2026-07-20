def test_buscar_api_key_invalida(client):
    response = client.post(
        "/buscar",
        headers={"X-API-Key": "chave-invalida"},
        json={"consulta": "Python"},
    )

    assert response.status_code == 401