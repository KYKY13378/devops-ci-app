"""Проверки HTTP интерфейса."""

import pytest
from app import create_app


@pytest.fixture()
def client():
    """Создать изолированный тестовый клиент."""
    application = create_app()
    application.config.update(TESTING=True)
    with application.test_client() as test_client:
        yield test_client


def test_health(client):
    """Проверить статус и тело ответа /health."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_index(client):
    """Проверить данные сервиса и версию."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-kim",
        "status": "running",
    }
