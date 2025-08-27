# SFXSensei — Multilingual Onomatopoeia Explorer (MVP)

Find the perfect sound‑word across languages. Semantic-ish search using TF‑IDF (fast, local) with a clean API and a tiny Streamlit UI.

## Quickstart

```bash
# 1) Create env
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 2) Install
pip install -r requirements.txt

# 3) Run API (terminal A)
uvicorn app.main:app --reload --port 8000

# 4) Run UI (terminal B)
streamlit run ui/streamlit_app.py
```

Then open Streamlit (it will print a local URL) and start searching.

## Endpoints

- `GET /health` → `{"ok": true}`
- `POST /search` → body:
```json
{
  "query": "gentle sleep",
  "languages": ["ja", "en"],
  "category": ["manner", "sound"],
  "domain": ["sleep"],
  "k": 10
}
```

## Repo Layout

```
sfxsensei/
├─ app/
│  ├─ main.py
│  ├─ models.py
│  └─ service/
│     ├─ search.py
│     └─ utils.py
├─ ui/
│  └─ streamlit_app.py
├─ app/data/
│  └─ onomato.jsonl
├─ scripts/
│  └─ build_index.py   # Optional: currently TF-IDF builds on load.
├─ tests/
│  └─ test_api.py
├─ .github/workflows/ci.yml
├─ requirements.txt
├─ LICENSE
└─ README.md
```

## Notes

- This MVP uses **TF‑IDF** for simple semantic matching (no GPU, no huge downloads).
- Add entries to `app/data/onomato.jsonl` (JSON Lines). Restart API/UI to reload.
- User submissions via API `/add` go to `app/data/user_submissions.jsonl` (not auto‑merged).

## Next Steps (Stretch)

- Swap TF‑IDF for multilingual sentence embeddings (sentence-transformers).
- Add a simple classifier (category/domain) and a creative generator with guardrails.
- Build a moderation panel and CSV/JSON export.
