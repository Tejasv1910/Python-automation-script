from gmail_service import get_gmail_service, fetch_unread_emails, mark_email_as_read
from email_parser import extract_email_data

service = get_gmail_service()
messages = fetch_unread_emails(service)

print(f"Unread emails found: {len(messages)}")

for msg in messages:
    data = extract_email_data(msg)
    print("-" * 40)
    print("From:", data["from"])
    print("Subject:", data["subject"])
    print("Date:", data["date"])
    print("Body:", data["body"][:100])

    mark_email_as_read(service, msg["id"])
