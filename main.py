# main.py
from scrapper.client import fetch_stories

def print_stories(stories):
    for s in stories:
        print("-" * 40)
        print(f"Title     : {s.title}")
        print(f"Author    : {s.author}")
        print(f"Score     : {s.score}")
        print(f"URL       : {s.url}")
        print(f"Timestamp : {s.timestamp}")

if __name__ == "__main__":
    print("TOP STORIES")
    top_stories = fetch_stories("topstories", limit=5)
    print_stories(top_stories)

    print("\nNEW STORIES")
    new_stories = fetch_stories("newstories", limit=5)
    print_stories(new_stories)
