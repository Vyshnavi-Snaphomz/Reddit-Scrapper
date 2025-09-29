import requests
from datetime import datetime
from db import posts_collection

def fetch_comments(subreddit, post_id, limit=5):
    """Fetch comments for a post and store them"""
    url = f"https://www.reddit.com/r/{subreddit}/comments/{post_id}.json?limit={limit}"
    headers = {"User-agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    data = response.json()

    comments = []
    if len(data) > 1:
        for comment in data[1]["data"]["children"]: 
            if comment["kind"] == "t1":
                c = comment["data"]
                comment_doc = {
                    "id": c.get("id"),
                    "author": c.get("author"),
                    "body": c.get("body"),
                    "ups": c.get("ups"),
                    "url": f"https://www.reddit.com{c.get('permalink')}",
                    "created_utc": datetime.utcfromtimestamp(c.get("created_utc")),
                }
                comments.append(comment_doc)

    posts_collection.update_one(
        {"id": post_id},
        {"$set": {"comments": comments}}
    )

    return comments
