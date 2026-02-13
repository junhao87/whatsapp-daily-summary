import os
import requests
from datetime import date

def build_message():
    today = date.today().isoformat()

    paragraph = "Completed system verification and basic testing."
    bullets = [
        "Issue: template approval pending",
        "Next: integrate summarizer API",
        "Automation: scheduled daily at 9AM"
    ]

    text = f"Daily Summary ({today})\n\n{paragraph}\n\n" + "\n".join([f"• {b}" for b in bullets])
    return text

def send_whatsapp_text(to_number: str, text: str):
    token = os.environ["WA_TOKEN"]
    phone_number_id = os.environ["WA_PHONE_NUMBER_ID"]

    url = f"https://graph.facebook.com/v20.0/{phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to_number,
        "type": "text",
        "text": {"body": text}
    }

    r = requests.post(url, headers=headers, json=payload)
    print(r.status_code)
    print(r.text)
    r.raise_for_status()

def main():
    recipients = os.environ["WA_RECIPIENTS"].split(",")
    msg = build_message()

    for to in recipients:
        send_whatsapp_text(to.strip(), msg)

if __name__ == "__main__":
    main()
