# OptiBot Mini-Clone

Automated pipeline that scrapes `support.optisigns.com` articles to clean Markdown, indexes them into a Gemini File Search Store via API, and syncs deltas daily via Docker / GitHub Actions.

## Project Structure

- `Ex1-DataCrawling/` — Node.js Zendesk API scraper (`Ex1-DataPulling.js`) exporting clean `<slug>.md` files and `manifest.json` to `Ex1-DataCrawling/data/`.
- `Ex2-AIAssistant/` — Gemini API uploader (`uploader_gemini.py`), RAG query test (`test_gemini.py`), free-tier workaround (`test_gemini_free.py`), `.env.sample`, and [`CHUNKING_STRATEGY.md`](Ex2-AIAssistant/CHUNKING_STRATEGY.md).
- `Ex3-Deploy/` — Daily job orchestrator (`main.py`) and container definition (`Dockerfile`).
- `.github/workflows/daily-job.yml` — Scheduled GitHub Actions workflow (`00:00 UTC` daily) with state caching, log artifact upload, and manifest commit.

## Setup & Local Run

**Prerequisites:** Node.js 22+, Python 3.10+, and a Gemini API key from [Google AI Studio](https://aistudio.google.com/).

```bash
npm ci --omit=dev
pip install -r Ex2-AIAssistant/requirements.txt
cp Ex2-AIAssistant/.env.sample .env   # set GEMINI_API_KEY (or API_KEY)
```

1. **Scrape articles (406 Markdown files in `Ex1-DataCrawling/data/`):**
   ```bash
   node Ex1-DataCrawling/Ex1-DataPulling.js
   ```
2. **Upload via API & test assistant:**
   ```bash
   python Ex2-AIAssistant/uploader_gemini.py
   python Ex2-AIAssistant/test_gemini.py         # File Search Store RAG (billing; GEMINI_MODEL configurable)
   python Ex2-AIAssistant/test_gemini_free.py    # Free-tier Files API workaround
   ```
3. **Run daily delta sync job:**
   ```bash
   python Ex3-Deploy/main.py
   ```

## Docker (runs once and exits `0`)

```bash
docker build -f Ex3-Deploy/Dockerfile -t optibot-daily-job .
docker run --rm -e API_KEY=your_gemini_api_key_here optibot-daily-job
```

> Both `API_KEY` and `GEMINI_API_KEY` environment variables are supported. Root `.dockerignore` excludes `.env`, `node_modules/`, and local state files from the image.

## Daily Job Logs & Chunking Strategy

- **Daily Job Logs / Artifact:** _Add your new GitHub Actions runs URL here after pushing (e.g. `https://github.com/<user>/<repo>/actions`)._ Each run uploads `daily-job.log` as an artifact, caches `gemini_state.json`, and commits `Ex1-DataCrawling/data/` only when articles change.
- **Chunking Strategy:** All 406 articles are consolidated in deterministic ID order into one JSON file (`2.11 MB`, 406 article-level semantic chunks) after stripping inline Base64 images (reducing the largest article from ~131 KB to ~8.7 KB). Change detection uses SHA-256 content hashing. See [`Ex2-AIAssistant/CHUNKING_STRATEGY.md`](Ex2-AIAssistant/CHUNKING_STRATEGY.md).

## Assistant Response Screenshot

Sample query: *"How do I add a YouTube video?"* (captured via `test_gemini_free.py` due to free-tier File Search billing limits; uses the verbatim OptiBot system prompt and cites `Article URL:`):

![Assistant Response Verification](AssistantResponse.png)
