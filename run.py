import os
from pathlib import Path
from flask import Flask

import model
from route import route

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".jfif"}


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")

    app.config["BASE_DIR"] = BASE_DIR
    app.config["UPLOAD_DIR"] = UPLOAD_DIR
    app.config["ALLOWED_EXT"] = ALLOWED_EXT

    # filtro Jinja
    app.jinja_env.filters["img_url"] = model.image_url_filter

    # registrar rutas estilo route(app)
    route(app)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5001)
