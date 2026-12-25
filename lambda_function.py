from session_gen import make_session
from datetime import date

VISITS_PER_DAY = 1000

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}
    session_date = params.get("date")or str(date.today())

    sessions = []
    for n in range(1, VISITS_PER_DAY + 1):
        sessions.append(make_session(n, session_date))
    return {"sessions": sessions}