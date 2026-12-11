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
