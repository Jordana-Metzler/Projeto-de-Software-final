# app.py
from flask import Flask, redirect, url_for
from auth import bp as auth_bp
from athletes import create_athletes_blueprint
from factory import create_atleta_dao

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "dev-secret-change-me"

    #Dependência injetada aqui
    app.config["ATLETA_DAO"] = create_atleta_dao()

    app.register_blueprint(auth_bp)
    app.register_blueprint(create_athletes_blueprint())  # blueprint recebe o DAO via current_app

    @app.route("/")
    def index():
        return redirect(url_for("auth.login"))
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
