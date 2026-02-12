from controller import (
    home,
    category,
    login_register_page,
    logout_page,
    upload_post_page,
    upload_post_submit,
    profile_uploads,
    profile_likes,
    edit_profile_page,
    api_register,
    api_login,
    api_logout,
    api_me,
    api_debug_likes,
    api_toggle_like,
    api_toggle_dislike,
    admin_dashboard,
    admin_review,
    admin_category,
    change_post_status,
    edit_profile_submit,
)


def route(app):
    # -------------------- Páginas --------------------

    @app.route("/", methods=["GET"], endpoint="home")
    def r_home():
        return home()

    @app.route("/categoria/<slug>", methods=["GET"], endpoint="category")
    def r_category(slug):
        return category(slug)

    @app.route("/login-register", methods=["GET"], endpoint="login_register_page")
    @app.route("/03_login-y-registr.html", methods=["GET"], endpoint="login_register_page_html")
    def r_login_register_page():
        return login_register_page()

    @app.route("/logout", methods=["GET"], endpoint="logout")
    def r_logout():
        return logout_page()

    @app.route("/subir", methods=["GET"], endpoint="upload_post_page")
    @app.route("/04_subir-not.html", methods=["GET"], endpoint="upload_post_page_html")
    def r_upload_post_page():
        return upload_post_page()

    @app.route("/subir", methods=["POST"], endpoint="upload_post_submit")
    def r_upload_post_submit():
        return upload_post_submit()

    @app.route("/perfil/subidas", methods=["GET"], endpoint="profile_uploads")
    @app.route("/05_perfil-subidas.html", methods=["GET"], endpoint="profile_uploads_html")
    def r_profile_uploads():
        return profile_uploads()

    @app.route("/perfil/likes", methods=["GET"], endpoint="profile_likes")
    @app.route("/05_perfil-likes.html", methods=["GET"], endpoint="profile_likes_html")
    def r_profile_likes():
        return profile_likes()

    @app.route("/perfil/editar", methods=["GET"], endpoint="edit_profile_page")
    @app.route("/06_editar-perfil.html", methods=["GET"], endpoint="edit_profile_page_html")
    def r_edit_profile_page():
        return edit_profile_page()
    @app.route("/perfil/editar", methods=["POST"], endpoint="edit_profile_submit")
    def r_edit_profile_submit():
        return edit_profile_submit()

    

    # -------------------- APIs (AJAX) --------------------

    @app.route("/api/register", methods=["POST"], endpoint="api_register")
    def r_api_register():
        return api_register()

    @app.route("/api/login", methods=["POST"], endpoint="api_login")
    def r_api_login():
        return api_login()

    @app.route("/api/logout", methods=["POST"], endpoint="api_logout")
    def r_api_logout():
        return api_logout()

    @app.route("/api/me", methods=["GET"], endpoint="api_me")
    def r_api_me():
        return api_me()

    @app.route("/api/debug/likes", methods=["GET"], endpoint="api_debug_likes")
    def r_api_debug_likes():
        return api_debug_likes()

    @app.route("/api/posts/<int:post_id>/like", methods=["POST"], endpoint="api_toggle_like")
    def r_api_toggle_like(post_id):
        return api_toggle_like(post_id)

    @app.route("/api/posts/<int:post_id>/dislike", methods=["POST"], endpoint="api_toggle_dislike")
    def r_api_toggle_dislike(post_id):
        return api_toggle_dislike(post_id)

    # -------------------- Admin --------------------

    @app.route("/admin", methods=["GET"], endpoint="admin_dashboard")
    def r_admin_dashboard():
        return admin_dashboard()

    @app.route("/admin/revisar-noticias", methods=["GET"], endpoint="admin_review")
    def r_admin_review():
        return admin_review()

    @app.route("/admin/crear-categoria", methods=["GET"], endpoint="admin_category")
    def r_admin_category():
        return admin_category()

    @app.route("/api/posts/<int:post_id>/status", methods=["POST"], endpoint="change_post_status")
    def r_change_post_status(post_id):
        return change_post_status(post_id)

    # -------------------- 404 --------------------

    @app.route("/<path:invalid_path>", endpoint="page_not_found")
    def page_not_found(invalid_path):
        return "Recurso no encontrado", 404
