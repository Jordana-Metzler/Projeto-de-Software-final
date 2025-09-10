
import sqlite3
from pathlib import Path
from threading import Lock

_DB_PATH = Path.home() / "campeonato_web.db"
_lock = Lock()
_instance = {"conn": None}

def get_connection():
    """Singleton de conexão: retorna sempre a mesma conexão (thread-safe simples)."""
    with _lock:
        if _instance["conn"] is None:
            conn = sqlite3.connect(_DB_PATH, check_same_thread=False)
            conn.row_factory = sqlite3.Row
            _instance["conn"] = conn
            init_schema(conn)
        return _instance["conn"]

def init_schema(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS atleta (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            posicao TEXT,
            federacao TEXT,
            data_nasc TEXT,
            numero INTEGER
        )
    """)
    # cria usuário admin/admin se não existir
    cur.execute("SELECT COUNT(*) AS n FROM usuario WHERE username=?", ("admin",))
    if cur.fetchone()["n"] == 0:
        from werkzeug.security import generate_password_hash
        cur.execute("INSERT INTO usuario (username, password_hash) VALUES (?,?)",
                    ("admin", generate_password_hash("admin")))
    conn.commit()
