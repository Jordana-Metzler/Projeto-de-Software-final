# factory.py
import os
from dao import AtletaDAOSQLite, AtletaDAO

class AtletaDAOMemory(AtletaDAO):
    def __init__(self):
        self._data = {}
        self._seq = 0
    def insert(self, a):
        self._seq += 1
        a = dict(a)
        a["id"] = self._seq
        self._data[self._seq] = a
    def update(self, a):
        self._data[a["id"]] = dict(a)
    def delete(self, athlete_id: int):
        self._data.pop(athlete_id, None)
    def find_by_id(self, athlete_id: int):
        return self._data.get(athlete_id)
    def find_all(self):
        return sorted(self._data.values(), key=lambda x: x["nome"])

def create_atleta_dao() -> AtletaDAO:
    backend = os.getenv("ATLETA_DAO", "sqlite").lower()
    if backend == "memory":
        return AtletaDAOMemory()
    return AtletaDAOSQLite()
