from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List
from pathlib import Path
import uuid
from .models import SearchRequest, SearchResponse, WordItem, AddItem
from .service.search import SearchEngine
from .service.utils import append_jsonl

app = FastAPI(title="SFXSensei API", version="0.1.0")

# CORS (allow localhost UI)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ENGINE = SearchEngine.load()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/filters")
def filters():
    return {
        "languages": ENGINE.languages(),
        "categories": ENGINE.categories(),
        "domains": ENGINE.domains(),
    }

@app.post("/search", response_model=SearchResponse)
def search(req: SearchRequest):
    items = []
    results = ENGINE.search(
        req.query, languages=req.languages, category=req.category, domain=req.domain, k=req.k
    )
    for r in results:
        items.append(
            WordItem(
                id=r.get("id", ""),
                language=r.get("language", ""),
                script=r.get("script", ""),
                romanization=r.get("romanization", ""),
                category=r.get("category", ""),
                domain=r.get("domain", ""),
                gloss_en=r.get("gloss_en", ""),
                gloss_local=r.get("gloss_local", ""),
                example_sentence=r.get("example_sentence", ""),
                example_translation=r.get("example_translation", ""),
                score=r.get("score", 0.0),
            )
        )
    return SearchResponse(items=items)

@app.post("/add")
def add(item: AddItem):
    record = item.model_dump()
    record["id"] = str(uuid.uuid4())
    append_jsonl(Path(__file__).resolve().parents[1] / "data" / "user_submissions.jsonl", record)
    return {"status": "queued", "id": record["id"]}
