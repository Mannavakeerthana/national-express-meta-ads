"""Run Meta collection followed by Claude-powered ad analysis."""
from dotenv import load_dotenv

load_dotenv()

import os
from collectors.meta_ads import BRANDS, fetch_brand_ads
from database.db import (
    save_ads, counts, total_count, analysis_counts,
)
from ai.analyzer import analyze_pending_ads

def main():
    for brand, aliases in BRANDS.items():
        print(f"\nCollecting: {brand}")
        try:
            rows = fetch_brand_ads(brand, aliases)
            inserted = save_ads(rows)
            print(f"API results matching Page name: {len(rows)} | New rows inserted: {inserted}")
        except Exception as exc:
            print(f"Collection failed for {brand}: {exc}")

    print("\nSQLite collection summary")
    for brand, count in counts():
        print(f"{brand}: {count} ads")
    print(f"Total unique ads stored: {total_count()}")

    if os.getenv("ANTHROPIC_API_KEY"):
        print("\nStarting Claude analysis for ads not analysed yet...")
        try:
            analysed = analyze_pending_ads()
            print(f"New ads analysed by Claude: {analysed}")
            print("AI analysis totals:")
            for brand, count in analysis_counts():
                print(f"{brand}: {count} analysed")
        except Exception as exc:
            print(f"Claude analysis failed: {exc}")
            print("Collected ads remain safely stored in SQLite.")
    else:
        print("\nANTHROPIC_API_KEY is not set; Claude analysis was skipped.")
        print("Set the key securely and rerun main.py to analyse stored ads.")

if __name__ == "__main__":
    main()
