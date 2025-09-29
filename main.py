from fetch_subreddits import get_subreddits_from_db, get_related_subreddits
from fetch_posts import fetch_posts
from fetch_comments import fetch_comments
from generate_embeddings import embed_posts_and_comments
from data_extraction_pipeline import collect_posts_comments
from match_feature import match_issues_to_features
from load_features import main as load_features 


def run_pipeline():
    load_features()
    get_related_subreddits()  # store related subreddits in DB
    related_subreddits = get_subreddits_from_db()
    print("Loaded subreddits from DB:", related_subreddits)

    #Fetching Posts & Comments
    for subreddit in related_subreddits:
        print(f"\nFetching from r/{subreddit} ...")
        posts = fetch_posts(subreddit)

        for post in posts:
            print(f"Inserted Post: {post['title']}")
            comments = fetch_comments(subreddit, post["id"], limit=10)
            print(f"   -> {len(comments)} comments fetched for post {post['id']}")

    
    embed_posts_and_comments()          #Embedding Posts & Comments
    collect_posts_comments()            #Extracting Issues from Texts
    match_issues_to_features()          #Matching Issues to Features
    

    print("\nPipeline complete! Data is now in MongoDB.")


if __name__ == "__main__":
    run_pipeline()
