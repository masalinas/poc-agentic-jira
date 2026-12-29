from fastapi.testclient import TestClient

from app.main import create_app


def get_client() -> TestClient:
    return TestClient(create_app())


def test_health() -> None:
    client = get_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_hello_default() -> None:
    client = get_client()
    response = client.get("/api/v1/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_hello_name() -> None:
    client = get_client()
    response = client.get("/api/v1/hello/Alice")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Alice!"}


def test_hello_name_trimmed() -> None:
    client = get_client()
    response = client.get("/api/v1/hello/%20Alice%20")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Alice!"}


def test_hello_name_whitespace_only_rejected() -> None:
    client = get_client()
    response = client.get("/api/v1/hello/%20%20%20")
    assert response.status_code == 422
