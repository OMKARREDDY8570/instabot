import os
from fastapi.responses import PlainTextResponse
from app.handler import process_message

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "testtoken")

def verify_webhook(request):
    params = request.query_params

    if params.get("hub.mode") == "subscribe":
        if params.get("hub.verify_token") == VERIFY_TOKEN:
            return PlainTextResponse(params.get("hub.challenge"))
        return PlainTextResponse("Verification failed", status_code=403)


def handle_webhook(data):
    try:
        entry = data.get("entry", [])
        for e in entry:
            messaging = e.get("messaging", [])
            for msg_event in messaging:
                if "message" in msg_event:
                    sender_id = msg_event["sender"]["id"]
                    text = msg_event["message"].get("text", "")
                    process_message(sender_id, text)
    except Exception as e:
        print("Error:", e)

    return {"status": "ok"}
