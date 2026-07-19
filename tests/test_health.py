def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200

    dados = response.json()

    assert dados["status"] == "ok"

    assert "version" in dados

    assert "environment" in dados

    assert "uptime" in dados

    assert "requests" in dados

    assert "tempo_medio_ms" in dados