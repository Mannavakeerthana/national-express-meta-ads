"""SQLite storage for collected Meta Ad Library metadata."""
import sqlite3
from pathlib import Path

DB_PATH = Path("data/transport_ads.sqlite3")

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS ads (
            ad_id TEXT PRIMARY KEY,
            brand TEXT NOT NULL,
            page_id TEXT,
            page_name TEXT,
            ad_text TEXT,
            headline TEXT,
            description TEXT,
            start_date TEXT,
            end_date TEXT,
            platforms TEXT,
            media_type TEXT,
            image_path TEXT,
            ad_snapshot_url TEXT,
            country TEXT,
            collection_date TEXT,
            notes TEXT
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_ads_brand ON ads(brand)")
    conn.commit()
    return conn

def save_ads(rows):
    if not rows:
        return 0
    columns = [
        "ad_id", "brand", "page_id", "page_name", "ad_text", "headline",
        "description", "start_date", "end_date", "platforms", "media_type",
        "image_path", "ad_snapshot_url", "country", "collection_date", "notes"
    ]
    sql = f"INSERT OR IGNORE INTO ads ({','.join(columns)}) VALUES ({','.join('?' for _ in columns)})"
    values = [[row.get(col, "") for col in columns] for row in rows]
    with connect() as conn:
        before = conn.total_changes
        conn.executemany(sql, values)
        inserted = conn.total_changes - before
    return inserted

def counts():
    with connect() as conn:
        return conn.execute(
            "SELECT brand, COUNT(*) FROM ads GROUP BY brand ORDER BY brand"
        ).fetchall()

def total_count():
    with connect() as conn:
        return conn.execute("SELECT COUNT(*) FROM ads").fetchone()[0]
