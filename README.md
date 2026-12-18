# Google Maps Scraper API: Python, JavaScript and n8n examples

Extract businesses from Google Maps by search term and location: name, category, address, phone, website, rating,
review count, opening hours and coordinates. No Google API key, no login, no proxies to manage.

These examples call [Google Maps Scraper API](https://apify.com/miskic/google-maps-scraper) on Apify, which costs
**$0.40 per 1,000 places** on the Starter plan. The free Apify plan is enough to try every example below.

## What you get

One row per place, for example:

| Field | Example |
|---|---|
| `title` | Refinery High End Coffee |
| `category` | Coffee shop |
| `address` | Street, postcode, city, country |
| `phone` | +49 30 ... |
| `website` | https://... |
| `rating` / `reviewsCount` | 4.8 / 1,200 |
| `openingHours` | `{ "monday": "8 AM–6 PM", ... }` |
| `latitude` / `longitude` | 52.53, 13.40 |
| `url` | link to the place on Google Maps |

The full rows are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python](python/run.py): saves places to `places.csv`.
   - [JavaScript](javascript/run.mjs): prints places as JSON.
   - [n8n](n8n/workflow.json): sends places to Google Sheets. Import it with **Workflows → Import from file**.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
```

### JavaScript

```bash
npm install apify-client
APIFY_TOKEN=your_token node javascript/run.mjs
```

### Any language, one HTTP call

```bash
curl -X POST "https://api.apify.com/v2/acts/miskic~google-maps-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchStringsArray": ["coffee shop"], "locationQuery": "Berlin, Germany", "maxCrawledPlacesPerSearch": 50}'
```

## Input

| Field | What it does | Example |
|---|---|---|
| `searchStringsArray` | What to search for, one search per item | `["dentist", "gym"]` |
| `locationQuery` | Where to search | `"Austin, Texas"` |
| `maxCrawledPlacesPerSearch` | Places per search | `100` |
| `placeMinimumStars` | Only places rated at least this | `"4"` |
| `website` | `allPlaces`, `withWebsite` or `withoutWebsite` | `"withoutWebsite"` |
| `skipClosedPlaces` | Drop closed places | `true` |
| `onlyNew` | Only places not returned by your earlier runs | `true` |

## Use cases

- **Lead lists:** every gym in 20 cities, with phone and website.
- **Web design leads:** places without a website (`"website": "withoutWebsite"`).
- **Market research:** count competitors by category and rating in an area.
- **Monitoring:** schedule a weekly run with `onlyNew` to get new businesses only.

## FAQ

**Is it cheaper than the Google Places API?** Places API bills per request and per field group, and returns at most
60 places per text search. Here you pay $0.40 per 1,000 places with every field included.

**How many places per search?** Google Maps shows about 120 places per search. For a big city, search by district
or postcode.

**Is scraping Google Maps legal?** It collects public business listings. Check the rules that apply to how you use
the data, for example GDPR for outreach to people in the EU.

## Links

- [Google Maps Scraper API on Apify](https://apify.com/miskic/google-maps-scraper)
- [Google Maps Reviews Scraper API](https://apify.com/miskic/google-maps-reviews-scraper)
- [All scrapers](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
