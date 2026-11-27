from logging import debug

from flask import Flask
from flask.templating import render_template

# Создаём приложение
app = Flask(__name__)


# Главная страница
@app.route("/")
def index():
    return render_template("index.html")


# Запуск приложения
if __name__ == "__main__":
    app.run(debug=False)
