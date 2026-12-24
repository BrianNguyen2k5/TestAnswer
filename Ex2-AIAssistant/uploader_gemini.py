import hashlib
import os
import re
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Cấu hình đường dẫn
BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent
MARKDOWN_DIR = ROOT_DIR / "Ex1-DataCrawling" / "data"
MANIFEST_PATH = MARKDOWN_DIR / "manifest.json"
STATE_FILE = BASE_DIR / "gemini_state.json"


def clean_markdown_content(text: str) -> str:
    """Loại bỏ ảnh base64 nội tuyến trong Markdown và HTML để giảm kích thước indexing."""
    text = re.sub(
        r"!\[[^\]]*\]\(data:image\/[a-zA-Z+-]+;base64,[^)]+\)",
        "[Embedded Image Removed]",
        text,
    )
    text = re.sub(
        r'src="data:image\/[a-zA-Z+-]+;base64,[^"]+"',
        'src="[Embedded Image Removed]"',
        text,
    )
    text = re.sub(
        r"src='data:image\/[a-zA-Z+-]+;base64,[^']+'",
        "src='[Embedded Image Removed]'",
        text,
    )
    return text


def compute_file_sha256(file_path: Path) -> str:
    """Tính mã băm SHA-256 của file để phát hiện thay đổi nội dung chính xác."""
    digest = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_consolidated_kb(local_articles: dict, markdown_dir: Path, output_path: Path) -> list:
    """Gộp các bài Markdown sạch thành một file JSON có thứ tự cố định."""
    articles_list = []
    for art_id in sorted(local_articles.keys()):
        art_info = local_articles[art_id]
        file_name = art_info["file_name"]
        file_path = markdown_dir / file_name
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            content = clean_markdown_content(content)
            articles_list.append(
                {
                    "id": art_id,
                    "title": art_info["title"],
                    "url": art_info["url"],
                    "category": art_info.get("category_name", ""),
                    "section": art_info.get("section_name", ""),
                    "content": content,
                }
            )

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(articles_list, f, indent=2, ensure_ascii=False)

    return articles_list


def main() -> None:
    # Tải biến môi trường từ thư mục gốc và Ex2-AIAssistant
    load_dotenv(dotenv_path=ROOT_DIR / ".env")
    load_dotenv(dotenv_path=BASE_DIR / ".env")

    # Kiểm tra xem thư mục markdown và manifest.json có tồn tại không
    if not MARKDOWN_DIR.exists() or not MANIFEST_PATH.exists():
        print(f"Error: {MARKDOWN_DIR} or manifest.json not found. Please run the scraper first.")
        raise SystemExit(1)

    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest_data = json.load(f)
    local_articles = manifest_data.get("articles", {})

    # Hỗ trợ cả GEMINI_API_KEY và API_KEY
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY or API_KEY is not set in the environment or .env file.")
        print("Please get a free API Key from Google AI Studio (https://aistudio.google.com/)")
        raise SystemExit(1)

    client = genai.Client(api_key=api_key)

    # Tải hoặc khởi tạo trạng thái Gemini
    state = {}
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                state = json.load(f)
        except Exception as e:
            print(f"Warning: Could not read existing state file: {e}. Reinitializing state.")

    # 1. Lấy hoặc Tạo mới File Search Store
    store_name = state.get("store_name")
    store = None
    store_was_recreated = False

    if store_name:
        try:
            store = client.file_search_stores.get(name=store_name)
            print(f"Found existing Gemini File Search Store: {store.name} (Display Name: {store.display_name})")
        except Exception as e:
            print(f"Could not retrieve Store {store_name}: {e}. Creating a new one...")
            store_name = None

    if not store_name:
        store = client.file_search_stores.create(
            config={
                "display_name": "optisigns-help-center",
            }
        )
        store_name = store.name
        state["store_name"] = store_name
        store_was_recreated = True
        print(f"Created new Gemini File Search Store: {store.name}")

    # Gộp tất cả các bài viết vào một file JSON để tránh rate limit khi tải từng file
    combined_kb_path = BASE_DIR / "combined_knowledge_base.json"
    print("\nGenerating consolidated knowledge base file...")
    articles_list = build_consolidated_kb(local_articles, MARKDOWN_DIR, combined_kb_path)
    kb_size_mb = combined_kb_path.stat().st_size / (1024 * 1024)
    current_hash = compute_file_sha256(combined_kb_path)

    print(f"Consolidated knowledge base created at: {combined_kb_path}")
    print(
        f"[LOG] Files processed: {len(articles_list)}/{len(local_articles)} articles | "
        f"Consolidated file: 1 JSON ({kb_size_mb:.2f} MB) | "
        f"Semantic chunks (article-level): {len(articles_list)} | "
        f"SHA-256: {current_hash[:12]}..."
    )

    # Kiểm tra thay đổi nội dung bằng SHA-256 hash
    last_uploaded_hash = state.get("last_uploaded_hash")
    if (
        not store_was_recreated
        and last_uploaded_hash == current_hash
        and state.get("file_name_in_store")
    ):
        print("No content changes detected in the knowledge base (SHA-256 match). Skipping upload.")
    else:
        print("Uploading consolidated knowledge base to Gemini File Search Store...")

        # Tạo lại store cũ nếu đang có dữ liệu trước đó để tránh trùng lặp tài liệu
        if not store_was_recreated and state.get("file_name_in_store"):
            print("Cleaning up old store to prevent duplicate documents...")
            try:
                client.file_search_stores.delete(name=store_name, config={"force": True})
                store = client.file_search_stores.create(
                    config={"display_name": "optisigns-help-center"}
                )
                store_name = store.name
                state["store_name"] = store_name
            except Exception as e:
                print(f"Could not recreate store: {e}. Proceeding with direct upload.")

        operation = client.file_search_stores.upload_to_file_search_store(
            file=str(combined_kb_path),
            file_search_store_name=store_name,
            config={"display_name": "optisigns_combined_kb"},
        )

        print("Waiting for indexing to complete...")
        while not operation.done:
            time.sleep(3)
            operation = client.operations.get(operation)

        print("Indexing complete!")
        state["last_uploaded_hash"] = current_hash
        state["file_name_in_store"] = "optisigns_combined_kb"
        state["article_count"] = len(articles_list)

    # Lưu trạng thái đã cập nhật
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

    print("\n=== GEMINI FILE SEARCH STORE SYNC REPORT ===")
    print(f"- Store Name: {store_name}")
    print(f"- Articles Indexed: {len(articles_list)} (1 consolidated JSON, {len(articles_list)} article-level chunks)")
    print(f"- Content Hash (SHA-256): {current_hash}")
    print(f"- Saved state to: {STATE_FILE}")
    print("============================================")
    print("\n[INFO] You can now use the following tool config in your Gemini interactions:")
    print(f'tools=[{{"type": "file_search", "file_search_store_names": ["{store_name}"]}}]')


if __name__ == "__main__":
    main()
