
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
from db import get_connection

bp = Blueprint("auth", __name__)

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        cur = get_connection().execute("SELECT * FROM usuario WHERE username=?", (username,))
        row = cur.fetchone()
        if row and check_password_hash(row["password_hash"], password):
            session["user"] = username
            flash("Login realizado!", "success")
            return redirect(url_for("athletes.list_create"))
        flash("Credenciais inválidas.", "danger")
        # mantém a topbar oculta mesmo com erro
        return render_template("login.html", title="Login", hide_topbar=True)

    # GET: exibe a página de login sem topbar
    return render_template("login.html", title="Login", hide_topbar=True)


@bp.route("/logout")
def logout():
    session.pop("user", None)
    flash("Sessão encerrada.", "info")
    return redirect(url_for("auth.login"))
