#  supplier-news-risk/services/news_api.py

import requests
import config.settings as settings

def fetch_news(query: str):
    url = "https://newsapi.org/v2/everything"
    params = {"q": query, "apiKey": settings.NEWS_API_KEY, "language": "en", "pageSize": 5}
    r = requests.get(url, params=params, timeout=15)
    return r.json().get("articles", [])
