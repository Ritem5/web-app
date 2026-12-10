from unittest.mock import MagicMock

import pytest

import blueprints.main as main_module
from app import create_app


@pytest.fixture
def mock_db(monkeypatch):
    cursor = MagicMock()
    cursor.fetchall.return_value = []
    cursor.fetchone.return_value = {"total": 0}

    conn = MagicMock()
    conn.cursor.return_value.__enter__.return_value = cursor
    monkeypatch.setattr(main_module, "get_connection", lambda: conn)
    return cursor


@pytest.fixture
def app():
    return create_app("testing")


@pytest.fixture
def client(app):
    return app.test_client()


def test_home_page_returns_200(client, mock_db):
    response = client.get("/")
    assert response.status_code == 200


def test_home_page_returns_html(client, mock_db):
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


def test_home_page_contains_title(client, mock_db):
    response = client.get("/")
    assert "Турниры киберспорта".encode("utf-8") in response.data


def test_home_page_contains_navigation(client, mock_db):
    response = client.get("/")
    assert "Турниры".encode("utf-8") in response.data
    assert "Команды".encode("utf-8") in response.data


def test_home_page_contains_auth_buttons(client, mock_db):
    response = client.get("/")
    assert "Войти".encode("utf-8") in response.data
    assert "Регистрация".encode("utf-8") in response.data
