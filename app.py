from flask import Flask, render_template

from config import DevConfig, ProdConfig, TestConfig

# Настройки приложения
config_by_name = {
    "development": DevConfig,
    "production": ProdConfig,
    "testing": TestConfig,
}


# Фабрика приложения
def create_app(config_name="development"):
    app = Flask(__name__)

    # Загружаем настройки
    app.config.from_object(config_by_name[config_name])

    # Главная страница
    @app.route("/")
    def index():
        return render_template("index.html")

    return app


# Создаём приложение
app = create_app("development")


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])
