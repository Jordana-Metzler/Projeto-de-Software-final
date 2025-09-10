
# Campeonato Web (Flask + SQLite)

- **Persistência**: SQLite (`~/campeonato_web.db`) via **Singleton** da conexão (`db.get_connection()`).
- **Interface Web**: Flask + HTML/CSS (templates em `templates/`).
- **Login**: sessão + senha com hash (`werkzeug.security`), usuário padrão **admin/admin**.
- **Padrões usados**: 
  - **Factory** para criação do DAO (`factory.create_atleta_dao` → `AtletaDAOSQLite`)
  - **Observer** para notificações (sinal `athlete_changed` + listener que vira mensagens na UI)
  - (**Singleton** já contemplado para conexão com banco)

## Rodar
```bash
# opcional: criar venv
python -m venv .venv && . .venv/bin/activate  # (Linux/Mac)
# Windows: py -m venv .venv && .venv\Scripts\activate

pip install -r requirements.txt
python app.py
# abra http://127.0.0.1:5000
```
