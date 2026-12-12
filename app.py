from db import check_connection
import logging
import os

from dotenv import load_dotenv

load_dotenv()

from flask import Flask, render_template

from blueprints import all_blueprints
from config import DevConfig, ProdConfig, TestConfig


config_by_name = {
    "development": DevConfig,
    "production": ProdConfig,
    "testing": TestConfig,
}


def configure_logging(app: Flask) -> None:
    if not app.logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("[%(asctime)s] %(levelname)s in %(module)s: %(message)s")
        handler.setFormatter(formatter)
        app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(403)
    def forbidden(error):
        return render_template("index.html"), 403

    @app.errorhandler(404)
    def not_found(error):
        return render_template("index.html"), 404

    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error("Internal server error: %s", error)
        return render_template("index.html"), 500


def create_app(config_name: str | None = None) -> Flask:
    env = config_name or os.getenv("FLASK_ENV", "production")
    cfg = config_by_name.get(env, ProdConfig)

    app = Flask(__name__)
    app.config.from_object(cfg)

    configure_logging(app)
    register_error_handlers(app)

    for bp in all_blueprints:
        app.register_blueprint(bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=False)
