import pymysql
from flask import current_app


def get_connection():
    """Create a connection to the application database."""
    return pymysql.connect(
        host=current_app.config["DB_HOST"],
        user=current_app.config["DB_USER"],
        password=current_app.config["DB_PASSWORD"],
        database=current_app.config["DB_NAME"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
    )


def check_connection():
    """Check whether the database connection works."""
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT DATABASE() AS db_name, CURRENT_USER() AS db_user")
            return cursor.fetchone()
    finally:
        connection.close()
