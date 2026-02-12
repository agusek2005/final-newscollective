from __future__ import annotations

from datetime import datetime
from typing import Optional, Iterable

import pymysql

from mysql_bd import db


SLUG_TO_CAT = {
    "politica": 1000,
    "economia": 2000,
    "deportes": 3000,
    "mundo": 4000,
    "espectaculos": 5000,
    "juegos": 6000,
}


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def get_user_by_id(user_id: int) -> Optional[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id, username, email, tipo_usuario FROM usuario WHERE id=%s",
                (int(user_id),),
            )
            return cur.fetchone()
    finally:
        conn.close()


def get_user_for_login(user_or_email: str) -> Optional[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM usuario WHERE username=%s OR email=%s",
                (user_or_email, user_or_email),
            )
            return cur.fetchone()
    finally:
        conn.close()


def user_exists(username: str, email: str) -> bool:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM usuario WHERE username=%s OR email=%s", (username, email))
            return bool(cur.fetchone())
    finally:
        conn.close()


def insert_user(username: str, email: str, pw_value: str, tipo_usuario: str = "usuario") -> int:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO usuario(username,email,pass,tipo_usuario) VALUES(%s,%s,%s,%s)",
                (username, email, pw_value, tipo_usuario),
            )
            user_id = int(cur.lastrowid)
        conn.commit()
        return user_id
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def post_likes(conn, post_id: int) -> int:
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) AS c FROM likep WHERE id_post=%s", (int(post_id),))
        row = cur.fetchone() or {"c": 0}
        return int(row["c"])


def post_dislikes(conn, post_id: int) -> int:
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) AS c FROM dislike WHERE id_post=%s", (int(post_id),))
        row = cur.fetchone() or {"c": 0}
        return int(row["c"])


def image_url_filter(img_path: str) -> str:
    """Convierte un path guardado en BD a filename para /static/uploads/<filename>."""
    if not img_path:
        return ""
    img_path = str(img_path).strip()
    if "/static/uploads/" in img_path:
        return img_path.split("/static/uploads/")[-1]
    if img_path.startswith("/"):
        return img_path.split("/")[-1]
    return img_path


def category_id(conn, slug: str) -> Optional[int]:
    slug = (slug or "").lower().strip()
    if not slug:
        return None

    candidates = ["nombre", "categoria", "nombre_categoria", "descripcion"]
    for col in candidates:
        try:
            with conn.cursor() as cur:
                cur.execute(f"SELECT id FROM categoria WHERE LOWER({col})=%s LIMIT 1", (slug,))
                row = cur.fetchone()
                if row and row.get("id") is not None:
                    return int(row["id"])
        except Exception:
            continue

    return SLUG_TO_CAT.get(slug)


def fetch_home_posts(limit: int = 12) -> list[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                  p.id,
                  p.titulo       AS title,
                  p.textarea     AS description,
                  p.img          AS image,
                  p.fechahora    AS created_at,
                  p.id_usuario   AS user_id,
                  p.id_categoria AS category_id,
                  p.estado,
                  u.username
                FROM post p
                JOIN usuario u ON u.id = p.id_usuario
                WHERE COALESCE(p.estado,'publico') <> 'oculto'
                ORDER BY p.fechahora DESC, p.id DESC
                LIMIT %s
                """,
                (int(limit),),
            )
            posts = cur.fetchall() or []

        out = []
        for p in posts:
            d = dict(p)
            d["likes"] = post_likes(conn, int(d["id"]))
            d["dislikes"] = post_dislikes(conn, int(d["id"]))
            out.append(d)
        return out
    finally:
        conn.close()


def fetch_category_posts(cat_id: int, fecha: Optional[str], keyword: str, limit: int = 50) -> list[dict]:
    conn = db()
    try:
        params: list = [int(cat_id)]
        q = """
            SELECT
              p.id,
              p.titulo       AS title,
              p.textarea     AS description,
              p.img          AS image,
              p.fechahora    AS created_at,
              p.id_usuario   AS user_id,
              p.id_categoria AS category_id,
              p.estado,
              u.username
            FROM post p
            JOIN usuario u ON u.id = p.id_usuario
            WHERE p.id_categoria = %s
              AND COALESCE(p.estado,'publico') <> 'oculto'
        """

        if fecha:
            q += "\n AND DATE(p.fechahora) = %s"
            params.append(fecha)

        if keyword:
            q += "\n AND (p.titulo LIKE %s OR p.textarea LIKE %s)"
            kw = f"%{keyword}%"
            params.extend([kw, kw])

        q += "\n ORDER BY p.fechahora DESC, p.id DESC\n LIMIT %s"
        params.append(int(limit))

        with conn.cursor() as cur:
            cur.execute(q, tuple(params))
            posts = cur.fetchall() or []

        out = []
        for p in posts:
            d = dict(p)
            d["likes"] = post_likes(conn, int(d["id"]))
            d["dislikes"] = post_dislikes(conn, int(d["id"]))
            out.append(d)
        return out
    finally:
        conn.close()


def fetch_user_posts(user_id: int) -> list[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                  p.id,
                  p.titulo       AS title,
                  p.textarea     AS description,
                  p.img          AS image,
                  p.fechahora    AS created_at,
                  p.id_usuario   AS user_id,
                  p.id_categoria AS category_id,
                  p.estado,
                  u.username
                FROM post p
                JOIN usuario u ON u.id = p.id_usuario
                WHERE p.id_usuario=%s
                ORDER BY p.fechahora DESC, p.id DESC
                """,
                (int(user_id),),
            )
            posts = cur.fetchall() or []

        out = []
        for p in posts:
            d = dict(p)
            d["likes"] = post_likes(conn, int(d["id"]))
            d["dislikes"] = post_dislikes(conn, int(d["id"]))
            out.append(d)
        return out
    finally:
        conn.close()


def fetch_liked_posts(user_id: int) -> list[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                  p.id,
                  p.titulo       AS title,
                  p.textarea     AS description,
                  p.img          AS image,
                  p.fechahora    AS created_at,
                  p.id_usuario   AS user_id,
                  p.id_categoria AS category_id,
                  p.estado,
                  u.username
                FROM likep l
                JOIN post p ON p.id = l.id_post
                JOIN usuario u ON u.id = p.id_usuario
                WHERE l.id_usuario=%s
                ORDER BY l.id DESC
                """,
                (int(user_id),),
            )
            posts = cur.fetchall() or []

        out = []
        for p in posts:
            d = dict(p)
            d["likes"] = post_likes(conn, int(d["id"]))
            d["dislikes"] = post_dislikes(conn, int(d["id"]))
            out.append(d)
        return out
    finally:
        conn.close()


def fetch_user_like_sets(user_id: int) -> tuple[set[int], set[int]]:
    """Devuelve (liked_set, disliked_set)"""
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_post FROM likep WHERE id_usuario=%s", (int(user_id),))
            liked = {int(r["id_post"]) for r in (cur.fetchall() or [])}

        with conn.cursor() as cur:
            cur.execute("SELECT id_post FROM dislike WHERE id_usuario=%s", (int(user_id),))
            disliked = {int(r["id_post"]) for r in (cur.fetchall() or [])}

        return liked, disliked
    finally:
        conn.close()


def insert_post(user_id: int, cat_id: int, title: str, description: str, image_url: str):
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO post(id_usuario, id_categoria, fechahora, titulo, textarea, img, estado)
                VALUES(%s,%s,%s,%s,%s,%s,%s)
                """,
                (
                    int(user_id),
                    int(cat_id),
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    title,
                    description,
                    image_url,
                    "publico",
                ),
            )
        conn.commit()
    except pymysql.err.IntegrityError:
        conn.rollback()
        raise
    finally:
        conn.close()


def toggle_like(user_id: int, post_id: int) -> dict:
    """Toggle like; si like -> borra dislike."""
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM likep WHERE id_usuario=%s AND id_post=%s",
                (int(user_id), int(post_id)),
            )
            row = cur.fetchone()
            if row:
                cur.execute("DELETE FROM likep WHERE id=%s", (row["id"],))
                liked = False
            else:
                cur.execute("INSERT INTO likep(id_usuario,id_post) VALUES(%s,%s)", (int(user_id), int(post_id)))
                cur.execute("DELETE FROM dislike WHERE id_usuario=%s AND id_post=%s", (int(user_id), int(post_id)))
                liked = True
        conn.commit()

        likes_count = post_likes(conn, int(post_id))
        dislikes_count = post_dislikes(conn, int(post_id))
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM dislike WHERE id_usuario=%s AND id_post=%s LIMIT 1",
                (int(user_id), int(post_id)),
            )
            disliked = bool(cur.fetchone())

        return {"liked": liked, "disliked": disliked, "likes": likes_count, "dislikes": dislikes_count}
    finally:
        conn.close()


def toggle_dislike(user_id: int, post_id: int) -> dict:
    """Toggle dislike; si dislike -> borra like."""
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM dislike WHERE id_usuario=%s AND id_post=%s",
                (int(user_id), int(post_id)),
            )
            row = cur.fetchone()
            if row:
                cur.execute("DELETE FROM dislike WHERE id=%s", (row["id"],))
                disliked = False
            else:
                cur.execute("INSERT INTO dislike(id_usuario,id_post) VALUES(%s,%s)", (int(user_id), int(post_id)))
                cur.execute("DELETE FROM likep WHERE id_usuario=%s AND id_post=%s", (int(user_id), int(post_id)))
                disliked = True
        conn.commit()

        dislikes_count = post_dislikes(conn, int(post_id))
        likes_count = post_likes(conn, int(post_id))
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM likep WHERE id_usuario=%s AND id_post=%s LIMIT 1",
                (int(user_id), int(post_id)),
            )
            liked = bool(cur.fetchone())

        return {"disliked": disliked, "liked": liked, "dislikes": dislikes_count, "likes": likes_count}
    finally:
        conn.close()


def fetch_admin_posts() -> list[dict]:
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT p.id, p.titulo, p.textarea, p.fechahora, p.estado,
                       u.username, c.nombre as categoria
                FROM post p
                LEFT JOIN usuario u ON p.id_usuario = u.id
                LEFT JOIN categoria c ON p.id_categoria = c.id
                ORDER BY p.fechahora DESC
                """
            )
            return cur.fetchall() or []
    finally:
        conn.close()


def update_post_status(post_id: int, nuevo_estado: str):
    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE post SET estado=%s WHERE id=%s", (nuevo_estado, int(post_id)))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
