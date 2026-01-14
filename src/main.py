import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from gmail_service import (
    get_gmail_service,
    fetch_unread_emails,
    mark_email_as_read
)
from email_parser import extract_email_data
from sheets_service import get_sheets_service, append_row
from config import SPREADSHEET_ID

MAX_CELL_LENGTH = 45000  # Safe limit below Google Sheets max


STATE_FILE = "state.json"


def load_state():
    if not os.path.exists(STATE_FILE):
        return {"processed_ids": []}
    with open(STATE_FILE, "r") as f:
        return json.load(f)


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def main():
    gmail_service = get_gmail_service()
    sheets_service = get_sheets_service()
    state = load_state()

    messages = fetch_unread_emails(gmail_service)

    for msg in messages:
        msg_id = msg["id"]

        if msg_id in state["processed_ids"]:
            continue

        data = extract_email_data(msg)

        content = data["body"] or ""

        # HARD safety truncation
        content = content[:45000]

        append_row(
            sheets_service,
            SPREADSHEET_ID,
            [
                data["from"],
                data["subject"],
                data["date"],
                content
            ]
        )



        mark_email_as_read(gmail_service, msg_id)
        state["processed_ids"].append(msg_id)

    save_state(state)
    print("Processing complete.")


if __name__ == "__main__":
    main()
