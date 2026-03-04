#  supplier-news-risk/workflow/fetch_suppliers.py

from services.google_sheet import read_sheet_rows

def fetch_suppliers():
    return read_sheet_rows()