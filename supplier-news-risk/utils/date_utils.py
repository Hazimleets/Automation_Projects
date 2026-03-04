#  supplier-news-risk/utils/date_utils.py

from datetime import datetime, timedelta

def excel_serial_to_date(serial: int):
    epoch = datetime(1899, 12, 30)  # Excel epoch
    return epoch + timedelta(days=serial)
