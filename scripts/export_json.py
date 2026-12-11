"""Convert the project CSV into a JSON array."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "national_express_ads.csv"
JSON_PATH = ROOT / "data" / "national_express_ads.json"

df = pd.read_csv(CSV_PATH, dtype=str).fillna("")
records = df.to_dict(orient="records")
JSON_PATH.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Exported {len(records)} record(s) to {JSON_PATH}")
