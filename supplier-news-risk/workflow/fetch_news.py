#  supplier-news-risk/workflow/fetch_news.py

from services.news_api import fetch_news

def fetch_news_for_supplier(supplier):
    return fetch_news(supplier.get("supplier_name", ""))
