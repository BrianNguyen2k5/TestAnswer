import os
import sys
import json
import subprocess
from pathlib import Path
from dotenv import load_dotenv

# Reconfigure stdout/stderr to UTF-8 to prevent cp1252 encoding crashes on Windows consoles
if sys.platform.startswith("win"):
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Define directory paths
DEPLOY_DIR = Path(__file__).resolve().parent
ROOT_DIR = DEPLOY_DIR.parent
EX2_DIR = ROOT_DIR / "Ex2-AIAssistant"
MARKDOWN_DIR = ROOT_DIR / "Ex1-DataCrawling" / "data"
MANIFEST_PATH = MARKDOWN_DIR / "manifest.json"

# Load environment variables from .env (root or Ex2-AIAssistant)
load_dotenv(dotenv_path=ROOT_DIR / ".env")
load_dotenv(dotenv_path=EX2_DIR / ".env")

def load_manifest():
    if MANIFEST_PATH.exists():
        try:
            with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[Warning] Could not read existing manifest.json file: {e}")
    return {"articles": {}, "last_scraped_at": None}

def run_scraper():
    print("\n--- STEP 1: RUNNING SCRAPER ---")
    scraper_path = ROOT_DIR / "Ex1-DataCrawling" / "Ex1-DataPulling.js"
    
    # Check if scraper exists
    if not scraper_path.exists():
        print(f"[Error] Scraper script not found at {scraper_path}")
        sys.exit(1)
        
    # Execute Node.js scraper
    result = subprocess.run(["node", str(scraper_path)], cwd=str(ROOT_DIR), capture_output=True, text=True, encoding="utf-8")
    
    print(result.stdout)
    if result.stderr:
        print("[Scraper Logs - Stderr]:", result.stderr)
        
    if result.returncode != 0:
        print(f"[Error] Scraper exited with code {result.returncode}")
        sys.exit(result.returncode)

def run_uploader():
    print("\n--- STEP 3: SYNCING WITH GEMINI VECTOR STORE ---")
    uploader_path = EX2_DIR / "uploader_gemini.py"
    
    if not uploader_path.exists():
        print(f"[Error] Uploader script not found at {uploader_path}")
        sys.exit(1)
        
    # Execute Python uploader
    result = subprocess.run([sys.executable, str(uploader_path)], cwd=str(EX2_DIR), capture_output=True, text=True, encoding="utf-8")
    
    print(result.stdout)
    if result.stderr:
        print("[Uploader Logs - Stderr]:", result.stderr)
        
    if result.returncode != 0:
        print(f"[Error] Uploader exited with code {result.returncode}")
        sys.exit(result.returncode)

# ID mới chưa có ở bản cũ                  -> added
# ID có ở cả 2 nhưng khác updated_at       -> updated
# ID giống nhau                            -> skipped
# ID có ở bản cũ nhưng biến mất ở bản mới  -> deleted
def compute_delta(old_articles: dict, new_articles: dict) -> dict:
    """Compare old and new manifest articles and return delta counts."""
    added_count = 0
    updated_count = 0
    skipped_count = 0
    deleted_count = 0

    for art_id, new_art in new_articles.items():
        if art_id not in old_articles:
            added_count += 1
        elif new_art.get("updated_at") != old_articles[art_id].get("updated_at"):
            updated_count += 1
        else:
            skipped_count += 1

    for art_id in old_articles:
        if art_id not in new_articles:
            deleted_count += 1

    return {
        "added": added_count,
        "updated": updated_count,
        "deleted": deleted_count,
        "skipped": skipped_count,
        "has_changes": (added_count > 0 or updated_count > 0 or deleted_count > 0),
    }


def main():
    # 1. Load previous manifest for delta comparison
    print("Reading previous manifest file...")
    old_manifest = load_manifest()
    old_articles = old_manifest.get("articles", {})
    
    # 2. Run the Node.js scraper to fetch latest articles
    run_scraper()
    
    print("Reading new manifest file...")
    new_manifest = load_manifest()
    new_articles = new_manifest.get("articles", {})
    
    # 3. Calculate delta (Added, Updated, Skipped, Deleted)
    print("\n--- STEP 2: CALCULATING DELTA ---")
    delta = compute_delta(old_articles, new_articles)
    added_count = delta["added"]
    updated_count = delta["updated"]
    deleted_count = delta["deleted"]
    skipped_count = delta["skipped"]
    
    # 4. Print delta report
    print("\n=== DELTA SYNC REPORT ===")
    print(f"- Added: {added_count}")
    print(f"- Updated: {updated_count}")
    print(f"- Deleted: {deleted_count}")
    print(f"- Skipped: {skipped_count}")
    print("=========================")
    
    # 5. Determine if sync is required
    has_changes = delta["has_changes"]
    
    # Edge case: If Gemini store state is missing (first run / lost cache), force upload
    state_file = EX2_DIR / "gemini_state.json"
    if not state_file.exists():
        has_changes = True
        print("[LOG] Store state file (gemini_state.json) not found. Forcing initial synchronization.")
        
    if has_changes:
        run_uploader()
    else:
        print("\n[LOG] No changes detected in the documents. Skipping Vector Store sync.")
        
    print("\nDaily Job completed successfully! (Exit 0)")

if __name__ == "__main__":
    main()
