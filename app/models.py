from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    languages: Optional[List[str]] = None
    category: Optional[List[str]] = None
    domain: Optional[List[str]] = None
    k: int = 10


class WordItem(BaseModel):
    id: str
    language: str
    script: str
    romanization: str
    category: str
    domain: str
    gloss_en: str
    gloss_local: str
    example_sentence: str
    example_translation: str
    score: float


class SearchResponse(BaseModel):
    items: List[WordItem]


class AddItem(BaseModel):
    language: str
    script: str
    romanization: str
    category: str
    domain: str
    gloss_en: str
    gloss_local: str
    example_sentence: str
    example_translation: str
    meta: Optional[Dict[str, Any]] = None
