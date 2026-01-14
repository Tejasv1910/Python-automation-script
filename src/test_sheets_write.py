from sheets_service import get_sheets_service, append_row
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from config import SPREADSHEET_ID


service = get_sheets_service()

append_row(
    service,
    SPREADSHEET_ID,
    ["test@example.com", "Test Subject", "2026-01-15", "This is a test row"]
)

print("Row added successfully")
