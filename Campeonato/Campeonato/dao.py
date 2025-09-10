# dao.py
from typing import List, Optional, Dict, Any
from abc import ABC, abstractmethod
from db import get_connection
from observer import athlete_changed

class AtletaDAO(ABC):
    @abstractmethod
    def insert(self, a: Dict[str, Any]) -> None: ...
    @abstractmethod
    def update(self, a: Dict[str, Any]) -> None: ...
    @abstractmethod
    def delete(self, athlete_id: int) -> None: ...
    @abstractmethod
    def find_by_id(self, athlete_id: int) -> Optional[Dict[str, Any]]: ...
    @abstractmethod
    def find_all(self) -> List[Dict[str, Any]]: ...

class AtletaDAOSQLite(AtletaDAO):
    def __init__(self):
        self.conn = get_connection()

    def insert(self, a: Dict[str, Any]) -> None:
        cur = self.conn.execute("""
            INSERT INTO atleta (nome, posicao, federacao, data_nasc, numero)
            VALUES (?,?,?,?,?)
        """, (a["nome"], a.get("posicao"), a.get("federacao"), a.get("data_nasc"), a.get("numero")))
        self.conn.commit()
        athlete_changed.send(self, action="criado", athlete_id=cur.lastrowid)

    def update(self, a: Dict[str, Any]) -> None:
        self.conn.execute("""
            UPDATE atleta
               SET nome=?, posicao=?, federacao=?, data_nasc=?, numero=?
             WHERE id=?
        """, (a["nome"], a.get("posicao"), a.get("federacao"), a.get("data_nasc"), a.get("numero"), a["id"]))
        self.conn.commit()
        athlete_changed.send(self, action="atualizado", athlete_id=a["id"])

    def delete(self, athlete_id: int) -> None:
        self.conn.execute("DELETE FROM atleta WHERE id=?", (athlete_id,))
        self.conn.commit()
        athlete_changed.send(self, action="excluido", athlete_id=athlete_id)

    def find_by_id(self, athlete_id: int):
        cur = self.conn.execute("SELECT * FROM atleta WHERE id=?", (athlete_id,))
        row = cur.fetchone()
        return dict(row) if row else None

    def find_all(self):
        cur = self.conn.execute("SELECT * FROM atleta ORDER BY nome")
        return [dict(r) for r in cur.fetchall()]
