# National Express — Meta Ad Library Research Dataset

A research dataset for documenting publicly viewable National Express advertisements in Meta Ad Library (United Kingdom).

## Collection status

- [x] Repository structure and collection notebook
- [x] CSV and JSON dataset files
- [x] Four preliminary ad records transcribed from supplied Meta Ad Details screenshots
- [x] Ad IDs and visible start dates recorded where shown
- [ ] Advertiser Page ID confirmed
- [ ] Snapshot URLs individually opened and verified
- [ ] Remaining ad fields checked against source details
- [ ] Any creative media cleared for redistribution

**Current dataset: 4 preliminary records.** These records are screenshot-based transcriptions and should be treated as provisional until each public snapshot is opened and checked. The `page_id` field is intentionally blank until the advertiser Page ID is confirmed from Meta. Do not substitute an Ad ID for a Page ID.

## Repository structure

```
national-express-meta-ads/
├── data/
│   ├── national_express_ads.csv
│   └── national_express_ads.json
├── images/
│   └── .gitkeep
├── notebooks/
│   └── National_Express_Meta_Ads.ipynb
├── scripts/
│   └── export_json.py
├── README.md
└── requirements.txt
```

## Dataset fields

| Field | Description |
|---|---|
| ad_id | Meta Ad Library identifier for an individual advertisement |
| page_name | Advertiser/Page name shown by Meta |
| page_id | Facebook Page identifier; leave blank until verified |
| ad_text | Primary ad text visible in the ad details |
| headline | Headline, where available |
| description | Link description, where available |
| start_date / end_date | Dates shown by Meta |
| platforms | Platforms listed by Meta |
| media_type | Image, video, carousel, or other format |
| image_path | Local path for a creative only when redistribution is permitted |
| ad_snapshot_url | Public Meta Ad Library snapshot URL |
| country | Country/filter used during collection |
| collection_date | Date the record was collected |
| notes | Source, verification status, and any uncertainty |

## Data quality and verification

- A non-empty Ad ID does not by itself make a record fully verified.
- Check each Ad ID against its individual Meta Ad Library details page.
- Open every snapshot URL and confirm it resolves to the intended advertisement.
- Confirm the advertiser Page ID from Meta's advertiser/Page information. Never copy an Ad ID into the Page ID field.
- Confirm platform icons and media type from the source; mark uncertain values in `notes`.
- Do not infer missing values. Keep unavailable fields blank.
- Keep CSV and JSON records aligned when making changes.

## Research and usage notes

- Use Meta Ad Library's public interface and follow its terms and access restrictions.
- Do not bypass login, access controls, rate limits, CAPTCHAs, or technical restrictions.
- Do not store access tokens, cookies, passwords, or personal account data in this repository.
- Retain source URLs and collection dates so records can be checked.
- Public visibility does not automatically grant permission to redistribute an advertisement's image, video, logo, or other creative material.
- Do not add third-party creative files to `images/` unless redistribution permission is clear. Metadata and public snapshot links can be retained separately.
- This is an independent research project and is not affiliated with or endorsed by Meta or National Express.

## License

No licence is granted for third-party advertisement text, images, logos, videos, or other creative assets. Add a licence for original project code or documentation only after reviewing the rights applicable to all included material.


## Live API collection and SQLite demonstration

This repository is the integrated runner for National Express, megabus, and FlixBus. It collects eligible UK Ad Library results through Meta's official `ads_archive` endpoint and stores metadata in a local SQLite database.

### Important collection limitations

- The API's keyword `search_terms` searches ad content; it does not mean "search by advertiser Page name". The script therefore checks returned `page_name` values against the expected brand aliases.
- For reliable advertiser-level collection, set the verified official Facebook Page IDs in `META_PAGE_IDS_NATIONAL_EXPRESS`, `META_PAGE_IDS_MEGABUS`, and `META_PAGE_IDS_FLIXBUS`. These IDs must be confirmed from Meta, never guessed.
- The API can only return records available to the authorised account and supported by Meta's UK/EU coverage and retention rules. **200+ records are a target, not a guarantee.**
- The API's selected fields do not identify image/video/carousel format. That field is left blank for later verification from the ad snapshot.
- The SQLite database is created locally at `data/transport_ads.sqlite3` and is intentionally excluded from Git.
- Never commit an access token, `.env`, cookies, or private account data.

### Run locally

1. Install Python 3.10 or newer.
2. Clone this repository and open its folder in a terminal.
3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and add your newly generated, private Meta token to `META_ACCESS_TOKEN`. Do not use the token previously pasted into chat; revoke it first.
5. Run:

```bash
python main.py
```

The program reports API results matching each Page name, newly inserted records, and the SQLite count by brand. Re-running it is safe: `ad_id` is the primary key and duplicate records are ignored.

### Inspect the database

```bash
python -c "import sqlite3; c=sqlite3.connect('data/transport_ads.sqlite3'); print(c.execute('SELECT brand, COUNT(*) FROM ads GROUP BY brand').fetchall())"
```

### API fields used

The collector requests the ad Library ID, Page ID/name, creative body, link title/description, delivery dates, publisher platforms, and snapshot URL. It does not download ad creative files.


## Claude-powered AI analysis

The pipeline uses two separate services for different tasks:

- **Meta Ad Library API:** retrieves eligible advertisement records.
- **Anthropic Claude API:** classifies the collected ad text and produces research fields for the competitor creative audit.

After Meta collection, `main.py` checks whether `ANTHROPIC_API_KEY` is configured. If it is, the AI module analyses ads that do not already have an analysis. Ads are sent in small batches to control request size and avoid re-analysing records already processed.

Claude analysis fields include offer type, evidence for the target audience, message theme, tone, call to action, creative angle, an evidence quote, and limitations. The prompt instructs Claude not to invent information or claim performance results that are not present in the supplied ad.

AI results are saved in the SQLite `ad_analyses` table, linked to the original `ads` row by Ad ID. The model name and analysis timestamp are also stored.

### Configure the Anthropic key securely

Add the following values to your private local `.env` file, or configure them as Colab Secrets:

```text
ANTHROPIC_API_KEY=your_private_anthropic_key
ANTHROPIC_MODEL=claude-sonnet-5-5
```

Never commit the real key. The repository contains only placeholders in `.env.example`.

Install dependencies and run the complete pipeline:

```bash
python -m pip install -r requirements.txt
python main.py
```

If the Anthropic key is absent, Meta collection still runs and Claude analysis is skipped. After adding the key, rerun `python main.py`; existing ads without an AI analysis will be processed.

### Inspect Claude analysis results

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("data/transport_ads.sqlite3")
df = pd.read_sql_query("""
    SELECT a.brand, a.page_name, a.ad_id, a.ad_text,
           x.analysis_json, x.model, x.analyzed_at
    FROM ads AS a
    JOIN ad_analyses AS x ON x.ad_id = a.ad_id
    ORDER BY a.brand, a.ad_id
""", conn)
display(df.head(20))
conn.close()
```

Claude-generated classifications are research assistance, not ground truth. Review a sample against the original Meta ad snapshots before drawing conclusions. A creative white-space conclusion should be based on patterns across brands, not a single ad.
