# QA Bot – Focused Web Crawler

A FastAPI service that crawls a set of seed URLs, skips non-content pages (login, cart, etc.), and returns cleaned text for each visited document. The crawler stays within a domain, respects a configurable depth, and removes cosmetic clutter—navbars, cookie banners, scripts—before extracting visible content.

## Features

- **Domain-scoped BFS crawler** with per-domain depth limits (default: 10 pages).
- **URL filtering** to avoid auth, account, cart, and other irrelevant sections.
- **Content cleaner** that strips scripts, navigation, forms, and cookie banners, keeping only visible text.
- **FastAPI endpoint** (`POST /api/web/crawl-url`) that accepts a list of URLs and responds with `{url, title, text}` tuples.

## Tech Stack

- **Language**: Python 3.12+
- **Framework**: FastAPI
- **HTTP Client / Parsing**: `requests`, `beautifulsoup4`
- **Web Server**: Uvicorn

## Getting Started

### 1. Clone & create a virtual environment

```bash
git clone <repo-url>
cd Bot-Q&A
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install fastapi uvicorn requests beautifulsoup4
```

_(Add a `requirements.txt` if you prefer pinning versions.)_

### 3. Run the API

```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for interactive Swagger docs.

## API Usage

`POST /api/web/crawl-url`

```json
{
  "url": ["https://example.com"]
}
```

**Sample Response**

```json
[
  {
    "url": "https://example.com",
    "title": "Example Domain",
    "html": "Example Domain\nThis domain is for use in illustrative examples..."
  }
]
```

Each entry includes the canonical URL, page title, and cleaned text (newline-delimited paragraphs).

## Project Structure

```
app/
├── api/
│   └── web.py           # FastAPI router exposing the crawl endpoint
├── crawl/
│   └── crawler.py       # BFS crawler + queue management
├── utils/
│   └── crawlingFilter.py # URL filters, link extraction, HTML cleaners
├── models/
│   └── webModel.py      # Pydantic request models
└── main.py              # FastAPI application factory and root route
```

## Extending the Crawler

- Adjust `SKIP_KEYWORDS` / `COOKIE_KEYWORDS` in `app/utils/crawlingFilter.py` to refine filtering.
- Tune `max_depth` inside `app/crawl/crawler.py` for larger or smaller crawls.
- Add persistence (e.g., a database) by replacing the in-memory list returned by `crawl()`.

---

Feel free to open issues or PRs for feature ideas, bug reports, or documentation improvements.
