# Gmail to Google Sheets Automation

This project automates the process of reading unread Gmail emails and storing
their details into a Google Sheets document using Google APIs and OAuth 2.0.

---

## Tech Stack
- Python 3
- Gmail API
- Google Sheets API
- OAuth 2.0

---

## Features
- Reads only unread emails from Gmail
- Extracts sender, subject, date, and email content
- Stores data into Google Sheets
- Prevents duplicate entries using message ID tracking
- Marks emails as read after processing
- Handles large email bodies safely (cell size limits)

---

## Project Structure
gmail-to-sheets/
│
├── src/
│ ├── gmail_service.py
│ ├── sheets_service.py
│ ├── email_parser.py
│ └── main.py
│
├── credentials/ # ignored by git
├── config.py
├── state.json
├── requirements.txt
├── .gitignore
└── README.md


---

## Setup Instructions

1. Create a Google Cloud project  
2. Enable Gmail API and Google Sheets API  
3. Configure OAuth consent screen (Testing mode)  
4. Download `credentials.json` and place it inside `credentials/`  
5. Install dependencies:
pip install -r requirements.txt
6. Run the automation:
python src/main.py


---

## Duplicate Prevention Logic
Each Gmail message has a unique `messageId`.  
Processed IDs are stored locally and skipped on subsequent runs to avoid duplicates.

---

## Security Notes
- OAuth tokens and credentials are not committed to the repository
- Access is limited to authorized test users only

---

## Author
Tejasv Rathore
