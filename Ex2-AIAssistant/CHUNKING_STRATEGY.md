# Data Ingestion & Chunking Strategy Report

### 1. Chunking Strategy

To optimize ingestion and retrieval, the pipeline uses **Consolidated JSON Ingestion** with **Automatic Semantic Chunking**:

- **JSON Consolidation**:
  - Uploading ~400 individual Markdown files through the Gemini API hits request rate limits and increases execution time. All articles (`id`, `title`, `url`, `category`, `section`, `content`) are sorted deterministically by article ID and consolidated into a single structured JSON file (`combined_knowledge_base.json`).
- **Base64 Cleansing**:
  - Support articles can embed inline Base64 images (for example, `8899727608083-How-to-use-the-QR-Scan-to-Interact-Touchless-QR-app.md` shrinks from **134,535 bytes (~131 KB)** to **8,864 bytes (~8.7 KB)** after stripping its Base64 image).
  - Both `Ex1-DataCrawling/Ex1-DataPulling.js` (during scraping) and `Ex2-AIAssistant/uploader_gemini.py` (during consolidation) strip inline Base64 images and replace them with `[Embedded Image Removed]`. The resulting consolidated knowledge base is **2.88 MB** across all 399 articles (raw Markdown total is **2.71 MB**, with zero remaining Base64 images).
- **SHA-256 Content Hashing**:
  - Uploads are skipped when the SHA-256 digest of `combined_knowledge_base.json` matches the last uploaded hash stored in `gemini_state.json`, preventing unnecessary re-indexing.
- **Semantic Chunking**:
  - When uploaded to the Gemini File Search Store, Google's managed RAG engine automatically chunks and embeds the JSON file, where each article object (title, URL, metadata, and Markdown body) represents a distinct semantic unit (399 article-level units) to improve retrieval precision and citation accuracy.

---

### 2. Embedding Log Format

`uploader_gemini.py` logs the article count, consolidated file size, semantic chunk count, and SHA-256 prefix on each run:

```text
[LOG] Files processed: 399/399 articles | Consolidated file: 1 JSON (2.88 MB) | Semantic chunks (article-level): 399 | SHA-256: <12-char-prefix>...
```
