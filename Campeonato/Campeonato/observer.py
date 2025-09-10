
from blinker import Signal

# assunto/event bus
athlete_changed = Signal("athlete-changed")

# Exemplo de "observer": registra uma função que reage ao sinal
_notifications = []

def on_athlete_changed(sender, action, athlete_id):
    _notifications.append(f"Atleta {action}: ID {athlete_id}")

# conecta o observer ao sinal
athlete_changed.connect(on_athlete_changed)

def pop_notifications():
    """Lê e limpa notificações (para exibir na UI)."""
    out = list(_notifications)
    _notifications.clear()
    return out
