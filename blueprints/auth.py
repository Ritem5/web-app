from flask import Blueprint, redirect, render_template, url_for

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    return render_template("index.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    return render_template("index.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    return redirect(url_for("main.index"))


@auth_bp.route("/profile", methods=["GET", "POST"])
def profile():
    return render_template("index.html")
