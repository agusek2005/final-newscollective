

import os
import re
from datetime import datetime
from pathlib import Path

import pymysql
from flask import (
    current_app,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename

import model
from mysql_bd import db



CATEGORY_MAP = {
    "1000": "politica",
    "2000": "economia",
    "3000": "deportes",
    "4000": "mundo",
    "5000": "espectaculos",
    "6000": "juegos",
}

CATEGORY_TEMPLATE = {
    "politica": "07ppolitica.html",
    "economia": "08peco.html",
    "deportes": "09pdepo.html",
    "mundo": "10pmundo.html",
    "espectaculos": "11pesp.html",
    "juegos": "12juegos.html",
}


# ---------- Helpers (no DB) ----------

def allowed_file(filename: str) -> bool:
    allowed_ext = current_app.config["ALLOWED_EXT"]
    return Path(filename).suffix.lower() in allowed_ext


def save_upload(fs):
    if not fs or not getattr(fs, "filename", ""):
        return None
    filename = secure_filename(fs.filename)
    if not filename:
        return None
    if not allowed_file(filename):
        return None

    upload_dir: Path = current_app.config["UPLOAD_DIR"]
    ext = Path(filename).suffix.lower()
    unique = f"{int(datetime.now().timestamp())}_{os.urandom(4).hex()}{ext}"
    fs.save(upload_dir / unique)
    return unique


def current_user():
    uid = session.get("user_id")
    if not uid:
        return None
    return model.get_user_by_id(int(uid))


def mark_like_flags(posts: list[dict]) -> list[dict]:
    uid = session.get("user_id")
    if not uid:
        for p in posts:
            p["liked"] = False
            p["disliked"] = False
        return posts

    liked_set, disliked_set = model.fetch_user_like_sets(int(uid))
    for p in posts:
        pid = int(p["id"])
        p["liked"] = pid in liked_set
        p["disliked"] = pid in disliked_set
    return posts


# ---------- Pages ----------

def home():
    template = "02_index-log.html" if session.get("user_id") else "01_index.html"
    published = request.args.get("published")

    posts = model.fetch_home_posts(limit=12)
    posts = mark_like_flags(posts)

    return render_template(
        template,
        posts=posts,
        user=current_user(),
        current_category=None,
        published=published,
    )


def category(slug: str):
    slug = (slug or "").lower().strip()
    if slug not in CATEGORY_TEMPLATE:
        return redirect(url_for("main.home"))

    fecha = request.args.get("fecha")
    keyword = (request.args.get("palabra-clave") or request.args.get("keyword") or "").strip()

    conn = db()
    try:
        cat_id = model.category_id(conn, slug)
    finally:
        conn.close()

    if cat_id is None:
        return redirect(url_for("main.home"))

    posts = model.fetch_category_posts(cat_id=int(cat_id), fecha=fecha, keyword=keyword, limit=50)
    posts = mark_like_flags(posts)

    return render_template(
        CATEGORY_TEMPLATE[slug],
        posts=posts,
        user=current_user(),
        current_category=slug,
        filter_fecha=fecha,
        filter_keyword=keyword,
    )


def login_register_page():
    return render_template("03_login-y-registr.html", user=current_user())


def logout_page():
    session.clear()
    return redirect(url_for("home"))


def upload_post_page():
    if not session.get("user_id"):
        return redirect(url_for("main.login_register_page"))
    error = request.args.get("error")
    return render_template("04_subir-not.html", user=current_user(), error=error)


def upload_post_submit():
    if not session.get("user_id"):
        return redirect(url_for("main.login_register_page"))

    title = (request.form.get("title") or "").strip()
    description = (request.form.get("description") or "").strip()
    cat_raw = (request.form.get("categoria") or request.form.get("category") or "").strip()

    image = request.files.get("archivo") or request.files.get("image")
    image_filename = save_upload(image)
    image_url = image_filename if image_filename else ""

    if not title or not description or not cat_raw:
        return redirect(url_for("main.upload_post_page"))

    conn = db()
    try:
        if cat_raw.isdigit():
            if cat_raw in CATEGORY_MAP:
                slug = CATEGORY_MAP[cat_raw]
                cat_id = model.category_id(conn, slug) or 0
            else:
                cat_id = int(cat_raw)
        else:
            cat_id = model.category_id(conn, cat_raw) or 0
    finally:
        conn.close()

    if not cat_id:
        return redirect(url_for("main.upload_post_page"))

    try:
        model.insert_post(
            user_id=int(session["user_id"]),
            cat_id=int(cat_id),
            title=title,
            description=description,
            image_url=image_url,
        )
    except pymysql.err.IntegrityError:
        return redirect(url_for("main.upload_post_page", error="integrity"))

    return redirect(url_for("home", published=1))


def profile_uploads():
    if not session.get("user_id"):
        return redirect(url_for("main.login_register_page"))

    posts = model.fetch_user_posts(int(session["user_id"]))
    posts = mark_like_flags(posts)

    return render_template("05_perfil-subidas.html", posts=posts, user=current_user())


def profile_likes():
    if not session.get("user_id"):
        return redirect(url_for("main.login_register_page"))

    posts = model.fetch_liked_posts(int(session["user_id"]))
    posts = mark_like_flags(posts)

    return render_template("05_perfil-likes.html", posts=posts, user=current_user())


def edit_profile_page():
    if not session.get("user_id"):
        return redirect(url_for("main.login_register_page"))
    return render_template("06_editar-perfil.html", user=current_user())

def edit_profile_submit():
    if not session.get("user_id"):
        return redirect(url_for("login_register_page"))

    uid = int(session["user_id"])

    # Según tu HTML:
    # - nombre => name="nombre"
    # - contraseña actual => name="password"
    # - contraseña nueva => name="npassword"
    nombre = (request.form.get("nombre") or "").strip()
    current_password = (request.form.get("password") or "").strip()
    new_password = (request.form.get("npassword") or "").strip()

    # Validaciones básicas
    if not current_password or not new_password:
        return redirect(url_for("edit_profile_page"))

    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT pass FROM usuario WHERE id=%s", (uid,))
            row = cur.fetchone()
            if not row:
                return redirect(url_for("edit_profile_page"))

            stored = row.get("pass") or ""
            if stored != current_password:
                # contraseña actual incorrecta
                return redirect(url_for("edit_profile_page"))

            # Actualiza nombre si vino (tu BD usa username)
            if nombre:
                cur.execute("UPDATE usuario SET username=%s WHERE id=%s", (nombre, uid))

            # Actualiza contraseña (texto plano)
            cur.execute("UPDATE usuario SET pass=%s WHERE id=%s", (new_password, uid))

        conn.commit()
    finally:
        conn.close()

    return redirect(url_for("edit_profile_page"))


# ---------- APIs (AJAX) ----------



def api_register():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    email = (data.get("email") or "").strip()
    password = (data.get("password") or "")

    if not username or not email or len(password) < 6:
        return jsonify({"ok": False, "error": "Datos inválidos"}), 400

    if not re.match(r"^[A-Za-z0-9_.]{1,20}$", username):
        return jsonify({"ok": False, "error": "Nombre de usuario inválido (solo letras, números, _ y ., hasta 20 chars)"}), 400

    if len(email) > 30:
        return jsonify({"ok": False, "error": "Email demasiado largo"}), 400

    if model.user_exists(username, email):
        return jsonify({"ok": False, "error": "Usuario o email ya existe"}), 409

    # Mantengo tu comportamiento: guardás pw_value como viene (texto plano) porque tu DB ya lo usa así.
    pw_value = password

    try:
        user_id = model.insert_user(username=username, email=email, pw_value=pw_value, tipo_usuario="usuario")
    except Exception:
        return jsonify({"ok": False, "error": "Error al crear usuario."}), 500

    session["user_id"] = int(user_id)
    session["username"] = username
    session.modified = True

    user = model.get_user_by_id(int(user_id))
    return jsonify({"ok": True, "user": user})




def api_login():
    data = request.get_json(silent=True) or {}
    user_or_email = (data.get("user") or data.get("email") or data.get("username") or "").strip()
    password = data.get("password") or ""

    if not user_or_email or not password:
        return jsonify({"ok": False, "error": "Datos inválidos"}), 400

    user = model.get_user_for_login(user_or_email)

    ok = False
    if user:
        stored = (user.get("pass") or "")
        if stored.startswith(("pbkdf2:", "scrypt:", "argon2:")):
            ok = check_password_hash(stored, password)
        else:
            ok = stored == password

    if not ok:
        return jsonify({"ok": False, "error": "Credenciales incorrectas"}), 401

    session["user_id"] = int(user["id"])
    session["username"] = user.get("username")
    session.modified = True

    return jsonify(
        {
            "ok": True,
            "user": {
                "id": int(user["id"]),
                "username": user.get("username"),
                "email": user.get("email"),
                "tipo_usuario": user.get("tipo_usuario", "usuario"),
            },
        }
    )


def api_logout():
    session.clear()
    return jsonify({"ok": True})


def api_me():
    u = current_user()
    if not u:
        return jsonify({"ok": False}), 401
    return jsonify({"ok": True, "user": u})


def api_debug_likes():
    uid = session.get("user_id")
    if not uid:
        return jsonify({"error": "not logged in"}), 401

    conn = db()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id_post FROM likep WHERE id_usuario=%s", (int(uid),))
            likes = [row["id_post"] for row in (cur.fetchall() or [])]
        return jsonify({"user_id": int(uid), "likes": likes})
    finally:
        conn.close()


def api_toggle_like(post_id: int):
    if not session.get("user_id"):
        return jsonify({"ok": False, "error": "not_logged"}), 401

    uid = int(session["user_id"])
    data = model.toggle_like(user_id=uid, post_id=int(post_id))
    return jsonify({"ok": True, **data})


def api_toggle_dislike(post_id: int):
    if not session.get("user_id"):
        return jsonify({"ok": False, "error": "not_logged"}), 401

    uid = int(session["user_id"])
    data = model.toggle_dislike(user_id=uid, post_id=int(post_id))
    return jsonify({"ok": True, **data})


def admin_dashboard():
    user = current_user()
    if not user or user.get("tipo_usuario") != "admin":
        return redirect(url_for("main.home"))
    return render_template("ADMIN01.html", user=user)


def admin_review():
    user = current_user()
    if not user or user.get("tipo_usuario") != "admin":
        return redirect(url_for("main.home"))

    posts = model.fetch_admin_posts()
    return render_template("ADMIN02.html", user=user, posts=posts)


def admin_category():
    user = current_user()
    if not user or user.get("tipo_usuario") != "admin":
        return redirect(url_for("main.home"))
    return render_template("ADMIN03.html", user=user)


def change_post_status(post_id: int):
    user = current_user()
    if not user or user.get("tipo_usuario") != "admin":
        return jsonify({"ok": False, "error": "No autorizado"}), 403

    data = request.get_json(silent=True) or {}
    nuevo_estado = data.get("activo")

    if nuevo_estado not in ("publico", "oculto"):
        return jsonify({"ok": False, "error": "Estado inválido"}), 400

    try:
        model.update_post_status(int(post_id), nuevo_estado)
        return jsonify({"ok": True})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 500
