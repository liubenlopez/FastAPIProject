from fastapi.testclient import TestClient


def test_client(client):
    assert type(client) == TestClient

# def test_root(client):
#     response = client.get("/")
#     assert response.status_code == 200    