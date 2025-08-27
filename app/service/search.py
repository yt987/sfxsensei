from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional, Dict, Any, Tuple
from pathlib import Path
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .utils import load_jsonl


@dataclass
class SearchEngine:
    data_path: Path
    entries: List[Dict[str, Any]]
    vectorizer: TfidfVectorizer
    matrix: np.ndarray

    @classmethod
    def load(cls, data_path: Path | None = None) -> "SearchEngine":
        if data_path is None:
            data_path = Path(__file__).resolve().parents[1] / "data"
        dataset = load_jsonl(data_path / "onomato.jsonl")
        documents = []
        for e in dataset:
            chunk = " ".join([
                e.get("script", ""),
                e.get("romanization", ""),
                e.get("gloss_en", ""),
                e.get("gloss_local", ""),
                e.get("example_sentence", ""),
                e.get("example_translation", ""),
                e.get("language", ""),
                e.get("category", ""),
                e.get("domain", ""),
            ])
            documents.append(chunk)
        vectorizer = TfidfVectorizer(ngram_range=(1,2), stop_words='english')
        matrix = vectorizer.fit_transform(documents)
        return cls(data_path=data_path, entries=dataset, vectorizer=vectorizer, matrix=matrix)

    def search(
        self, query: str, *, languages: Optional[List[str]] = None,
        category: Optional[List[str]] = None, domain: Optional[List[str]] = None, k: int = 10
    ) -> List[Dict[str, Any]]:
        if not query.strip():
            return []
        q = self.vectorizer.transform([query])
        sims = cosine_similarity(q, self.matrix).ravel()
        # Build ranked list
        ranked_idx = np.argsort(-sims)
        results: List[Dict[str, Any]] = []
        for idx in ranked_idx:
            e = self.entries[int(idx)].copy()
            if languages and e.get("language") not in set(languages):
                continue
            if category and e.get("category") not in set(category):
                continue
            if domain and e.get("domain") not in set(domain):
                continue
            e["score"] = float(sims[int(idx)])
            results.append(e)
            if len(results) >= k:
                break
        return results

    def languages(self) -> List[str]:
        return sorted({e.get("language", "") for e in self.entries if e.get("language")})

    def categories(self) -> List[str]:
        return sorted({e.get("category", "") for e in self.entries if e.get("category")})

    def domains(self) -> List[str]:
        return sorted({e.get("domain", "") for e in self.entries if e.get("domain")})
