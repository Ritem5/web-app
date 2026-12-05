from blueprints.admin import admin_bp
from blueprints.auth import auth_bp
from blueprints.main import main_bp
from blueprints.teams import teams_bp
from blueprints.tournaments import tournaments_bp

all_blueprints = [
    main_bp,
    auth_bp,
    teams_bp,
    tournaments_bp,
    admin_bp,
]
