# National Express — Meta Ad Library Research Dataset

A reproducible research project for collecting and analysing publicly viewable advertisements associated with **National Express** in Meta Ad Library.

## Project status

- [x] Repository structure and collection notebook
- [x] CSV and JSON data templates
- [x] Validation and README gallery helpers
- [ ] Verified Meta Ad Library records
- [ ] Permitted creative image files

**Important:** This repository currently contains project scaffolding, not a completed collection of advertisements. No ad records or creative images have been fabricated.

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

## Getting started in Google Colab

1. Open [the notebook](notebooks/National_Express_Meta_Ads.ipynb) in GitHub and choose **Open in Colab** (or upload it to Colab).
2. Run the setup and validation cells.
3. Search for **National Express** in [Meta Ad Library](https://www.facebook.com/ads/library/), selecting the United Kingdom and the relevant ad category/filter.
4. Record only information you can verify from the public ad details and snapshot page.
5. Download or save creative files only where you have permission to redistribute them. A publicly viewable ad is not automatically free to reuse.
6. Add verified rows to the CSV/JSON dataset and place permitted image files in `images/`.
7. Review the data and commit your changes to this repository.

## Dataset fields

| Field | Description |
|---|---|
| ad_id | Meta Ad Library identifier |
| page_name | Advertiser/Page name shown by Meta |
| page_id | Page identifier, if displayed |
| ad_text | Primary ad text, where available |
| headline | Headline, where available |
| description | Link description, where available |
| start_date / end_date | Dates shown by Meta |
| platforms | Platforms listed for the ad |
| media_type | Image, video, carousel, or other |
| image_path | Local path for a permitted creative |
| ad_snapshot_url | Public Ad Library snapshot URL |
| country | Country/filter used during collection |
| collection_date | Date the record was collected |
| notes | Caveats or missing fields |

## Research and compliance notes

- Use Meta Ad Library's public interface and follow its terms and access restrictions.
- Do not bypass login, access controls, rate limits, CAPTCHAs, or technical restrictions.
- Do not store access tokens, cookies, passwords, or personal account data in this repository.
- Keep source URLs and collection dates so records can be checked.
- Do not infer missing values. Leave them blank and explain in `notes`.
- Before publishing images, check copyright, licensing, and any applicable usage restrictions. When redistribution is not clearly permitted, keep the image out of the public repository and retain only permitted metadata and the public snapshot URL.

## Citation and attribution

For each record, retain the public Meta Ad Library snapshot URL. This project is an independent research dataset and is not affiliated with or endorsed by Meta or National Express.

## License

No licence is granted for third-party advertisement text, images, logos, or other creative assets. If you want to license your own original code or documentation, add a suitable licence after reviewing third-party content rights.
