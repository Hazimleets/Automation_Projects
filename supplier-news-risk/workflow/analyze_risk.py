#  supplier-news-risk/workflow/analyze_risk.py

from utils.risk_scoring import score_risk

def analyze_supplier_risk(supplier, articles):
    result = score_risk(articles)
    return {**supplier, "articles": articles, "risk_level": result["level"], "risk_score": result["score"], "reason": result["reason"]}
