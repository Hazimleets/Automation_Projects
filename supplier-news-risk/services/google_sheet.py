# supplier-news-risk/services/google_sheet.py

from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
import config.settings as settings

def read_sheet_rows():
    creds = Credentials.from_service_account_file(
        settings.GOOGLE_SERVICE_ACCOUNT_JSON,
        scopes=["https://www.googleapis.com/auth/spreadsheets.readonly"]
    )
    service = build("sheets", "v4", credentials=creds)
    result = service.spreadsheets().values().get(
        spreadsheetId=settings.SHEET_ID,
        range=settings.SHEET_NAME
    ).execute()

    values = result.get("values", [])
    if not values:
        return []

    headers = values[0]
    rows = []
    for row in values[1:]:
        rows.append({headers[i]: row[i] if i < len(row) else "" for i in range(len(headers))})
    return rows
