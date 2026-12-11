"""SQLite storage for collected Meta ads and Claude analyses."""
import json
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
    conn.execute("""
        CREATE TABLE IF NOT EXISTS ad_analyses (
            ad_id TEXT PRIMARY KEY REFERENCES ads(ad_id),
            brand TEXT NOT NULL,
            analysis_json TEXT NOT NULL,
            model TEXT NOT NULL,
            analyzed_at TEXT NOT NULL
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_ads_brand ON ads(brand)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_analysis_brand ON ad_analyses(brand)")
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
        return conn.total_changes - before

def fetch_unanalysed_ads():
    with connect() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("""
            SELECT a.ad_id, a.brand, a.page_name, a.ad_text, a.headline,
                   a.description, a.platforms, a.start_date, a.end_date
            FROM ads AS a
            LEFT JOIN ad_analyses AS x ON x.ad_id = a.ad_id
            WHERE x.ad_id IS NULL
            ORDER BY a.brand, a.ad_id
        """).fetchall()
        return [dict(row) for row in rows]

def save_analyses(items, model):
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat()
    values = [
        (item["ad_id"], item["brand"], json.dumps(item["analysis"], ensure_ascii=False),
         model, now)
        for item in items
    ]
    if not values:
        return 0
    with connect() as conn:
        conn.executemany("""
            INSERT OR REPLACE INTO ad_analyses
            (ad_id, brand, analysis_json, model, analyzed_at)
            VALUES (?, ?, ?, ?, ?)
        """, values)
        return len(values)

def counts():
    with connect() as conn:
        return conn.execute(
            "SELECT brand, COUNT(*) FROM ads GROUP BY brand ORDER BY brand"
        ).fetchall()

def total_count():
    with connect() as conn:
        return conn.execute("SELECT COUNT(*) FROM ads").fetchone()[0]

def analysis_counts():
    with connect() as conn:
        return conn.execute(
            "SELECT brand, COUNT(*) FROM ad_analyses GROUP BY brand ORDER BY brand"
        ).fetchall()
