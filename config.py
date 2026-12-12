import os


class Config:
    SECRET_KEY = os.getenv("FLASK_SECRET_KEY") or os.getenv("SECRET_KEY", "dev-secret-key")
    MAX_CONTENT_LENGTH = 4 * 1024 * 1024  # NFR-005: 4 МБ на запрос
    MAX_FILE_SIZE = 1 * 1024 * 1024  # NFR-005: 1 МБ на файл
    ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
    UPLOAD_FOLDER = os.path.join("static", "uploads")
    PER_PAGE = 6  # NFR-007: 6 турниров на страницу

    DB_HOST = os.getenv("DB_HOST", "db")
    DB_USER = os.getenv("DB_USER", "tournament_app")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "tournament_db")


class DevConfig(Config):
    DEBUG = True


class ProdConfig(Config):
    DEBUG = False


class TestConfig(Config):
    TESTING = True
    DEBUG = False
