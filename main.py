"""Run the live Meta Ad Library collection for three UK coach operators."""
from dotenv import load_dotenv\nload_dotenv()\n\nfrom collectors.meta_ads import BRANDS, fetch_brand_ads
from database.db import save_ads, counts, total_count

def main():
    all_rows = []
    for brand, aliases in BRANDS.items():
        print(f"\nCollecting: {brand}")
        try:
            rows = fetch_brand_ads(brand, aliases)
            inserted = save_ads(rows)
            print(f"API results matching Page name: {len(rows)} | New rows inserted: {inserted}")
            all_rows.extend(rows)
        except Exception as exc:
            print(f"Collection failed for {brand}: {exc}")
    print("\nSQLite database summary")
    for brand, count in counts():
        print(f"{brand}: {count}")
    print(f"Total unique ads stored: {total_count()}")
    if not all_rows:
        print("\nNo new matching records were collected. Check API access, Page IDs, and search coverage.")

if __name__ == "__main__":
    main()
