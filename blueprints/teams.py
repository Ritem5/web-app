from flask import Blueprint, render_template

teams_bp = Blueprint("teams", __name__, url_prefix="/teams")


@teams_bp.route("/")
def list_teams():
    return render_template("index.html")
