import base64
from email.utils import parsedate_to_datetime

def extract_email_data(message):
    headers = message["payload"]["headers"]

    email_data = {
        "from": "",
        "subject": "",
        "date": "",
        "body": ""
    }

    for header in headers:
        name = header["name"].lower()
        value = header["value"]

        if name == "from":
            email_data["from"] = value
        elif name == "subject":
            email_data["subject"] = value
        elif name == "date":
            email_data["date"] = parsedate_to_datetime(value).isoformat()

    # Extract body
    parts = message["payload"].get("parts", [])
    body = ""

    if parts:
        for part in parts:
            if part["mimeType"] == "text/plain":
                data = part["body"].get("data")
                if data:
                    body = base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")
                    break
    else:
        data = message["payload"]["body"].get("data")
        if data:
            body = base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

    email_data["body"] = body.strip()
    return email_data
