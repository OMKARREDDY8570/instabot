import os
import requests
from app.parser import parse_input
from app.fake_data import generate_fake_attendance

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")

def send_message(recipient_id, text):
    url = "https://graph.facebook.com/v18.0/me/messages"
    params = {"access_token": PAGE_ACCESS_TOKEN}
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": text}
    }
    requests.post(url, params=params, json=payload)


def process_message(user_id, text):
    text = text.strip()

    if text.lower() == "start":
        reply = (
            "📘 Attendance Bot (Demo)\n\n"
            "Enter your details:\n"
            "<roll_number> <password>\n\n"
            "Example:\n"
            "24691a37b6 Password@123"
        )
        send_message(user_id, reply)
        return

    parsed = parse_input(text)

    if parsed:
        roll, _ = parsed
        data = generate_fake_attendance(roll)
        send_message(user_id, data)
    else:
        send_message(user_id, "❌ Invalid format. Type 'start' to begin.")
