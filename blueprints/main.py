from flask import Blueprint, current_app, render_template, request
from db import get_connection

main_bp = Blueprint("main", __name__)

SORTS = {
    "new_desc": "t.created_at DESC",
    "new_asc": "t.created_at ASC",
    "title_asc": "t.title ASC",
    "title_desc": "t.title DESC",
}


def _parse_page(raw: str) -> int:
    return int(raw) if raw.isdigit() and int(raw) > 0 else 1


def _parse_game(raw: str) -> int:
    return int(raw) if raw.isdigit() else 0


@main_bp.route("/")
def index():
    q = request.args.get("q", "").strip()
    game_id = _parse_game(request.args.get("game", "0"))
    sort = request.args.get("sort", "new_desc")
    if sort not in SORTS:
        sort = "new_desc"
    order_sql = SORTS[sort]
    page = _parse_page(request.args.get("page", "1"))
    per_page = current_app.config.get("PER_PAGE", 6)

    where_parts = ["t.status IN ('published', 'in_progress')"]
    params: list = []

    if q:
        where_parts.append("(t.title LIKE %s OR t.description LIKE %s)")
        params.extend([f"%{q}%", f"%{q}%"])

    if game_id:
        where_parts.append("t.game_id = %s")
        params.append(game_id)

    where_sql = " AND ".join(where_parts)

    games = []
    tournaments = []
    total = 0
    total_pages = 1

    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM games ORDER BY name")
            games = cursor.fetchall()

            cursor.execute(
                f"SELECT COUNT(*) AS total FROM tournaments t WHERE {where_sql}",
                params,
            )
            total = cursor.fetchone()["total"]
            total_pages = max(1, (total + per_page - 1) // per_page)
            page = min(page, total_pages)
            offset = (page - 1) * per_page

            cursor.execute(
                f"SELECT t.id, t.title, t.description, t.status, t.start_date, "
                f"t.end_date, t.banner, t.registration_type, t.max_participants, "
                f"g.name AS game_name "
                f"FROM tournaments t "
                f"JOIN games g ON g.id = t.game_id "
                f"WHERE {where_sql} "
                f"ORDER BY {order_sql} "
                f"LIMIT %s OFFSET %s",
                params + [per_page, offset],
            )
            tournaments = cursor.fetchall()
    finally:
        conn.close()

    return render_template(
        "index.html",
        tournaments=tournaments,
        games=games,
        total=total,
        total_pages=total_pages,
        page=page,
        q=q,
        game_id=game_id,
        sort=sort,
    )


@main_bp.route("/history")
def history():
    return render_template(
        "index.html",
        tournaments=[],
        games=[],
        total=0,
        total_pages=1,
        page=1,
        q="",
        game_id=0,
        sort="new_desc",
    )
