from datetime import datetime, timedelta

# ------------------------------------------------------------
# Sample data representing posts in the feed
# ------------------------------------------------------------
posts = [
    {
        "id": 1,
        "author": "Alice",
        "relation": "close_friend",
        "likes": 20,
        "created_at": datetime.now() - timedelta(minutes=10)
    },
    {
        "id": 2,
        "author": "Bob",
        "relation": "group",
        "likes": 5,
        "created_at": datetime.now() - timedelta(minutes=2)
    },
    {
        "id": 3,
        "author": "Charlie",
        "relation": "close_friend",
        "likes": 3,
        "created_at": datetime.now() - timedelta(minutes=60)
    },
    {
        "id": 4,
        "author": "Dave",
        "relation": "page",
        "likes": 100,
        "created_at": datetime.now() - timedelta(minutes=120)
    }
]

# ------------------------------------------------------------
# Weights for different relationship types
# ------------------------------------------------------------
relation_weights = {
    "close_friend": 50,
    "group": 10,
    "page": 5
}

# ------------------------------------------------------------
# Scoring function to compute relevance of each post
# ------------------------------------------------------------
def compute_score(post):
    score = 0

    # relationship weight
    score += relation_weights.get(post["relation"], 0)

    # engagement weight
    score += post["likes"] * 2

    # recency weight
    age_minutes = (datetime.now() - post["created_at"]).total_seconds() / 60
    recency_score = max(0, 100 - age_minutes)

    score += recency_score

    return score

# ------------------------------------------------------------
# Main function to compute scores and sort posts
# ------------------------------------------------------------
def main():
    # compute score for each post
    for post in posts:
        post["score"] = compute_score(post)

    # sort posts by score in descending order
    feed = sorted(posts, key=lambda x: x["score"], reverse=True)

    # print sorted feed
    for p in feed:
        print(p["author"], p["score"])

if __name__ == "__main__":
    main()