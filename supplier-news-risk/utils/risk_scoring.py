#  supplier-news-risk/utils/risk_scoring.py

def score_risk(articles):
    text = " ".join([(a.get("title","") + a.get("description","")).lower() for a in articles])

    high_keywords = ["fraud", "legal", "bankrupt", "default"]
    medium_keywords = ["complaint", "delay", "warning", "issue"]

    if any(word in text for word in high_keywords):
        return {"level": "High", "score": 0.9, "reason": "High risk keywords detected"}
    if any(word in text for word in medium_keywords):
        return {"level": "Medium", "score": 0.6, "reason": "Medium risk indicators found"}
    return {"level": "Low", "score": 0.2, "reason": "No significant risks found"}
