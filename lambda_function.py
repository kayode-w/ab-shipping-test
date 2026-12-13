from session_gen import make_session

def lambda_handler(event, context):
    sessions = []
    for n in range(1, 6):
        sessions.append(make_session(n, "2026-12-13"))
    return {"sessions": sessions}