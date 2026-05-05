class SessionMemory:
    def __init__(self):
        self.sessions = {}

    def add_turn(self, session_id, message):
        self.sessions.setdefault(session_id, []).append(message)

    def get_history(self, session_id):
        return self.sessions.get(session_id, [])


memory = SessionMemory()