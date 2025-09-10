# athletes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from observer import pop_notifications

def create_athletes_blueprint():
    bp = Blueprint("athletes", __name__, url_prefix="/athletes")

    def get_dao():
        # 👉 pega a abstração injetada
        return current_app.config["ATLETA_DAO"]

    def login_required(func):
        from functools import wraps
        @wraps(func)
        def wrapper(*args, **kwargs):
            if "user" not in session:
                return redirect(url_for("auth.login"))
            return func(*args, **kwargs)
        return wrapper

    # -----------------------
    # LISTAGEM + BUSCA (GET)
    # -----------------------
    @bp.route("/", methods=["GET"])
    @login_required
    def list_create():
        dao = get_dao()
        atletas = dao.find_all()

        q = request.args.get("q", "").strip()
        if q:
            from unicodedata import normalize

            def norm(s):
                if s is None:
                    return ""
                return normalize("NFKD", str(s)).encode("ascii", "ignore").decode("ascii").lower()

            nq = norm(q)
            atletas = [a for a in atletas if nq in norm(a.get("nome", ""))]

        notes = pop_notifications()
        return render_template("athletes.html", atletas=atletas, notes=notes)

    # -------------
    # FORM NOVO
    # -------------
    @bp.route("/new", methods=["GET"])
    @login_required
    def new_form():
        # objeto "a" vazio para o template
        a = {
            "id": None,
            "nome": "",
            "posicao": "",
            "federacao": "",
            "data_nasc": "",
            "numero": 0,
        }
        # action aponta para a rota que cria
        return render_template("athlete_form.html", a=a, action=url_for("athletes.create"))

    # -------------
    # CRIAR (POST)
    # -------------
    @bp.route("/", methods=["POST"])
    @login_required
    def create():
        dao = get_dao()
        try:
            a = {
                "nome": request.form.get("nome","").strip(),
                "posicao": request.form.get("posicao"),
                "federacao": request.form.get("federacao"),
                "data_nasc": request.form.get("data_nasc"),
                "numero": int(request.form.get("numero") or 0),
            }
            dao.insert(a)
            flash("Registro salvo.", "success")
        except Exception as e:
            flash(f"Erro: {e}", "danger")
        return redirect(url_for("athletes.list_create"))

    # -------------
    # VER (GET /<id>)
    # -------------
    @bp.route("/<int:athlete_id>", methods=["GET"])
    @login_required
    def show(athlete_id: int):
        dao = get_dao()
        a = dao.find_by_id(athlete_id)
        if not a:
            flash("Atleta não encontrado.", "danger")
            return redirect(url_for("athletes.list_create"))
        return render_template("athlete_show.html", a=a)

    # -------------
    # EDITAR (FORM)
    # -------------
    @bp.route("/<int:athlete_id>/edit", methods=["GET"])
    @login_required
    def edit_form(athlete_id: int):
        dao = get_dao()
        a = dao.find_by_id(athlete_id)
        if not a:
            flash("Athlete not found.", "danger")
            return redirect(url_for("athletes.list_create"))
        return render_template("athlete_form.html", a=a, action=url_for("athletes.update", athlete_id=athlete_id))

    # -------------
    # ATUALIZAR (POST /<id>)
    # -------------
    @bp.route("/<int:athlete_id>", methods=["POST"])
    @login_required
    def update(athlete_id: int):
        dao = get_dao()
        try:
            a = {
                "id": athlete_id,
                "nome": request.form.get("nome","").strip(),
                "posicao": request.form.get("posicao"),
                "federacao": request.form.get("federacao"),
                "data_nasc": request.form.get("data_nasc"),
                "numero": int(request.form.get("numero") or 0),
            }
            dao.update(a)
            flash("Registro atualizado.", "success")
        except Exception as e:
            flash(f"Erro: {e}", "danger")
        return redirect(url_for("athletes.list_create"))

    # -------------
    # EXCLUIR (POST)
    # -------------
    @bp.route("/delete/<int:athlete_id>", methods=["POST"])
    @login_required
    def delete(athlete_id: int):
        dao = get_dao()
        try:
            dao.delete(athlete_id)
            flash("Registro excluído.", "warning")
        except Exception as e:
            flash(f"Erro: {e}", "danger")
        return redirect(url_for("athletes.list_create"))

    return bp
