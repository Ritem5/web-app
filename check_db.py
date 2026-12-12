from app import create_app
from db import check_connection

app = create_app()

with app.app_context():
    result = check_connection()
    print("Database:", result["db_name"])
    print("User:", result["db_user"])
