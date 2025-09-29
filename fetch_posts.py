import requests
from datetime import datetime
from db import posts_collection

# from fetch_subreddits import get_subreddits_from_db, get_related_subreddits
# from fetch_comments import fetch_comments

def fetch_posts(subreddit, limit=5):
    """Fetch top posts from a subreddit and store in MongoDB"""
    url = f"https://www.reddit.com/r/{subreddit}/top.json?limit={limit}"
    headers = {"User-agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    data = response.json()

    posts = []
    for post in data["data"]["children"]:
        p = post["data"]
        post_doc = {
            "id": p.get("id"),
            "title": p.get("title"),
            "selftext": p.get("selftext"),
            "author_fullname": p.get("author_fullname"),
            "url": p.get("url"),
            "score": p.get("score"),
            "upvote_ratio": p.get("upvote_ratio"),
            "num_comments": p.get("num_comments"),
            "created_utc": datetime.utcfromtimestamp(p.get("created_utc")),
            "subreddit": subreddit,
            "comments": []
        }
        posts.append(post_doc)

        posts_collection.update_one({"id": post_doc["id"]}, {"$set": post_doc}, upsert=True)
    
    return posts

# if __name__ == "__main__":
#     get_related_subreddits()  # store related subreddits in DB
#     related_subreddits = get_subreddits_from_db()
#     print("Loaded subreddits from DB:", related_subreddits)

#     #Fetching Posts & Comments
#     for subreddit in related_subreddits:
#         print(f"\nFetching from r/{subreddit} ...")
#         posts = fetch_posts(subreddit)

#         for post in posts:
#             print(f"Inserted Post: {post['title']}")
#             comments = fetch_comments(subreddit, post["id"], limit=10)
#             print(f"   -> {len(comments)} comments fetched for post {post['id']}")



