def test_stats(client):

    response = client.get("/stats")

    assert response.status_code == 200

    dados = response.json()

    assert "requests" in dados

    assert "tempo_medio_ms" in dados

    assert "noticias_processadas" in dados

    assert "inicio" in dados