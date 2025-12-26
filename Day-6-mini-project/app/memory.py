from langchain_core.chat_history import InMemoryChatMessageHistory

_session = {}

def get_session_history(session_id: str):
    if session_id not in _session:
        _session[session_id] = InMemoryChatMessageHistory()
    return _session[session_id]