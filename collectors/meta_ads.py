"""Meta Ad Library API collector. Never print or commit access tokens."""
import os
import requests
from datetime import datetime, timezone

API_VERSION = os.getenv("META_API_VERSION", "v27.0")
BASE_URL = f"https://graph.facebook.com/{API_VERSION}/ads_archive"
FIELDS = ",".join([
    "id", "page_id", "page_name", "ad_creation_time",
    "ad_creative_bodies", "ad_creative_link_titles",
    "ad_creative_link_descriptions", "ad_delivery_start_time",
    "ad_delivery_stop_time", "ad_snapshot_url", "publisher_platforms"
])

BRANDS = {
    "National Express": ["national express"],
    "megabus": ["megabus", "megabusuk"],
    "FlixBus": ["flixbus", "flix bus"],
}

def _matches_brand(page_name, aliases):
    name = (page_name or "").casefold()
    return any(alias in name for alias in aliases)

def fetch_brand_ads(brand, aliases, limit_pages=20):
    """Fetch GB Ad Library results and retain records whose Page name matches brand.

    Keyword searches are not a substitute for known Page IDs: they search ad content.
    For more complete Page-level collection, set META_PAGE_IDS_<BRAND> after verifying
    the official Page IDs in Meta. Never guess Page IDs.
    """
    token = os.getenv("META_ACCESS_TOKEN")
    if not token:
        raise RuntimeError("META_ACCESS_TOKEN is missing. Add it to your local environment or Colab Secrets.")
    terms = brand
    page_ids_key = "META_PAGE_IDS_" + "".join(c if c.isalnum() else "_" for c in brand.upper())
    page_ids = os.getenv(page_ids_key, "").strip()
    params = {
        "ad_reached_countries": '["GB"]',
        "ad_type": "ALL",
        "ad_active_status": "ALL",
        "fields": FIELDS,
        "limit": 100,
        "access_token": token,
    }
    if page_ids:
        params["search_page_ids"] = page_ids
    else:
        params["search_terms"] = terms
        params["search_type"] = "KEYWORD_UNORDERED"

    session = requests.Session()
    url = BASE_URL
    results = []
    pages = 0
    while url and pages < limit_pages:
        response = session.get(url, params=params if pages == 0 else None, timeout=45)
        try:
            payload = response.json()
        except ValueError:
            raise RuntimeError(f"Meta API returned non-JSON response (HTTP {response.status_code}).")
        if response.status_code >= 400 or "error" in payload:
            err = payload.get("error", {})
            # Do not include request URL: it can contain the access token.
            raise RuntimeError(
                f"Meta API error {err.get('code', response.status_code)}: "
                f"{err.get('message', 'Request failed')}"
            )
        for ad in payload.get("data", []):
            if _matches_brand(ad.get("page_name"), aliases):
                results.append(normalize_ad(ad, brand))
        url = payload.get("paging", {}).get("next")
        pages += 1
    return results

def normalize_ad(ad, brand):
    bodies = ad.get("ad_creative_bodies") or []
    titles = ad.get("ad_creative_link_titles") or []
    descriptions = ad.get("ad_creative_link_descriptions") or []
    return {
        "ad_id": str(ad.get("id", "")),
        "brand": brand,
        "page_id": str(ad.get("page_id", "")),
        "page_name": ad.get("page_name", ""),
        "ad_text": " | ".join(bodies),
        "headline": " | ".join(titles),
        "description": " | ".join(descriptions),
        "start_date": ad.get("ad_delivery_start_time", ""),
        "end_date": ad.get("ad_delivery_stop_time", ""),
        "platforms": ", ".join(ad.get("publisher_platforms") or []),
        "media_type": "",
        "image_path": "",
        "ad_snapshot_url": ad.get("ad_snapshot_url", ""),
        "country": "GB",
        "collection_date": datetime.now(timezone.utc).date().isoformat(),
        "notes": "Collected via Meta Ad Library API. Media type is not provided by the selected API fields; verify from snapshot.",
    }
