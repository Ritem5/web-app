from flask import Blueprint, render_template

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/users")
def users():
    return render_template("index.html")


@admin_bp.route("/games")
def games():
    return render_template("index.html")
