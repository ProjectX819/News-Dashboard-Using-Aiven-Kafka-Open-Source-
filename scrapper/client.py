# scraper/hn_client.py
import requests
from typing import List
from scrapper.models import Story

BASE_URL = "https://hacker-news.firebaseio.com/v0"


def fetch_story_ids(story_type: str) -> List[int]:
    """
    story_type: topstories | newstories | beststories | askstories | showstories
    """
    url = f"{BASE_URL}/{story_type}.json"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def fetch_story(story_id: int) -> Story:
    url = f"{BASE_URL}/item/{story_id}.json"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    return Story(
        id=data["id"],
        title=data.get("title", ""),
        url=data.get("url"),
        score=data.get("score", 0),
        author=data.get("by", ""),
        timestamp=data.get("time", 0)
    )


def fetch_stories(story_type: str, limit: int = 10) -> List[Story]:
    ids = fetch_story_ids(story_type)
    stories = []

    for story_id in ids[:limit]:
        try:
            stories.append(fetch_story(story_id))
        except Exception as e:
            print(f"Failed to fetch story {story_id}: {e}")

    return stories
