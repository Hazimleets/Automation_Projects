# supplier-news-risk/workflow/notify_slack.py

from services.slack import post_slack

def notify_slack(supplier):
    articles = supplier.get("articles", [])

    # format article list in plain text
    if articles:
        article_text = "\n\n".join(
            [f"{a.get('title','No title')} ({a.get('url')})" for a in articles]
        )
    else:
        article_text = "No related news found."

    message = f"""🚨 Supplier Risk Alert: {supplier.get('supplier_name')} ({supplier.get('supplier_id')})

*Description*

Supplier: {supplier.get('supplier_name')} ({supplier.get('supplier_id')})
Risk Level: {supplier['risk_level']} (Score: {supplier['risk_score']})
Reason: {supplier['reason']}

*Recent Articles:*
{article_text}
"""
    # send message to Slack
    post_slack({"text": message})
