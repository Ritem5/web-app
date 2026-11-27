import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")


class DevConfig(Config):
    DEBUG = True


class ProdConfig(Config):
    DEBUG = False


class TestConfig(Config):
    TESTING = True
    DEBUG = False
