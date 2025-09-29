import requests
from db import db
from rag_generation import is_realestate_us

subreddits_collection = db["subreddits"]

def get_related_subreddits(query="realestate", limit=11, save_to_db=True):
    """Fetch related subreddits and store only US real-estate ones"""
    url = f"https://www.reddit.com/subreddits/search.json?q={query}&limit={limit}"
    headers = {"User-agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    data = response.json()

    subreddits = []
    for sub in data["data"]["children"]:
        name = sub["data"]["display_name"]
        title = sub["data"].get("title", "")
        description = sub["data"].get("public_description", "")

        # Use classifier from rag_generation.py
        text_to_check = f"{name} {title} {description}"
        if is_realestate_us(text_to_check):
            subreddits.append(name)

            if save_to_db:
                subreddits_collection.update_one(
                    {"name": name},
                    {"$set": {
                        "name": name,
                        "query": query,
                        "title": title,
                        "description": description
                    }},
                    upsert=True
                )

    return subreddits


def get_subreddits_from_db(query=None):
    """Fetch stored subreddits"""
    if query:
        docs = subreddits_collection.find({"query": query}, {"_id": 0, "name": 1})
    else:
        docs = subreddits_collection.find({}, {"_id": 0, "name": 1})
    return [doc["name"] for doc in docs]


if __name__ == "__main__":
    related = get_related_subreddits("realestate", limit=20)
    print("Stored US Real Estate Subreddits:", related)
