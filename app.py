import logging
import os
import secrets

from dotenv import load_dotenv
from flask import Flask, abort, render_template, request, session

from blueprints import all_blueprints
from config import DevConfig, ProdConfig, TestConfig
from db import get_connection

load_dotenv()

config_by_name = {
    "development": DevConfig,
    "production": ProdConfig,
    "testing": TestConfig,
}


def generate_csrf_token() -> str:
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)
    return session["csrf_token"]


def get_current_user() -> dict | None:
    user_id = session.get("user_id")
    if not user_id:
        return None
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, nickname, email, role FROM users WHERE id = %s",
                (user_id,),
            )
            return cursor.fetchone()
    finally:
        conn.close()


def configure_logging(app: Flask) -> None:
    if not app.logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("[%(asctime)s] %(levelname)s in %(module)s: %(message)s")
        handler.setFormatter(formatter)
        app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)


def _render_error(code: int):
    return (
        render_template(
            "index.html",
            tournaments=[],
            games=[],
            total=0,
            total_pages=1,
            page=1,
            q="",
            game_id=0,
            sort="new_desc",
        ),
        code,
    )


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(403)
    def forbidden(error):
        return _render_error(403)

    @app.errorhandler(404)
    def not_found(error):
        return _render_error(404)

    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error("Internal server error: %s", error)
        return _render_error(500)


def create_app(config_name: str | None = None) -> Flask:
    env = config_name or os.getenv("FLASK_ENV", "production")
    cfg = config_by_name.get(env, ProdConfig)

    app = Flask(__name__)
    app.config.from_object(cfg)

    configure_logging(app)
    register_error_handlers(app)

    @app.before_request
    def check_csrf():
        if request.method == "POST" and not app.config.get("TESTING"):
            form_token = request.form.get("csrf_token", "")
            session_token = session.get("csrf_token", "")
            if not form_token or form_token != session_token:
                abort(403)

    @app.context_processor
    def inject_globals():
        return {
            "csrf_token": generate_csrf_token,
            "current_user": get_current_user(),
        }

    for bp in all_blueprints:
        app.register_blueprint(bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=False)
