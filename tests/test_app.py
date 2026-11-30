import pytest

from app import create_app


@pytest.fixture
def app():
    app = create_app("testing")
    return app


@pytest.fixture
def client(app):
    return app.test_client()


def test_home_page_returns_200(client):
    response = client.get("/")

    assert response.status_code == 200


def test_home_page_returns_html(client):
    response = client.get("/")

    assert response.content_type.startswith("text/html")


def test_testing_config(app):
    assert app.config["TESTING"] is True
    assert app.config["DEBUG"] is False


def test_production_config():
    app = create_app("production")

    assert app.config["DEBUG"] is False


def test_development_config():
    app = create_app("development")

    assert app.config["DEBUG"] is True

def test_home_page_contains_title(client):
    response = client.get("/")
    assert "Турниры киберспорта".encode("utf-8") in response.data


def test_home_page_contains_navigation(client):
    response = client.get("/")
    assert "Турниры".encode("utf-8") in response.data
    assert "Команды".encode("utf-8") in response.data


def test_home_page_contains_auth_buttons(client):
    response = client.get("/")
    assert "Войти".encode("utf-8") in response.data
    assert "Регистрация".encode("utf-8") in response.data
