from dataclasses import dataclass
from typing import Optional


@dataclass
class Story:
    id: int
    title: str
    url: Optional[str]
    score: int
    author: str
    timestamp: int