from flask import Blueprint, render_template

tournaments_bp = Blueprint("tournaments", __name__, url_prefix="/tournaments")


@tournaments_bp.route("/<int:tournament_id>")
def detail(tournament_id: int):
    return render_template("index.html")
