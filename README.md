# Google Maps Scraper API: Leads, Emails & Popular Times (Python, JS, n8n & MCP)

Extract businesses from Google Maps by search term, city or exact latitude/longitude radius: name, category, address,
phone, website, rating, review count, opening hours and coordinates — plus optional website emails/WhatsApp/socials,
Popular Times busyness graphs and diff-only change monitoring. No Google API key, no login, no proxies to manage.

These examples call [Google Maps Scraper API: Leads & Emails](https://apify.com/miskic/google-maps-scraper) on Apify (**$0.40 per 1,000
places** on Starter; optional add-ons: website contacts **$1.50/1K sites read**, Popular Times **$1.00/1K places
checked**). The free Apify plan is enough to run every example below.

## What you get

One row per place:

| Field | Example |
|---|---|
| `title` | Café Brecht |
| `category` / `categories` | Coffee shop / `["Coffee shop"]` |
| `address` | Bertolt-Brecht-Platz 2, 10117 Berlin, Germany |
| `phone` | +49 30 27698798 |
| `website` | https://cafebrecht.com/ |
| `rating` / `reviewsCount` | 4.9 / 146 |
| `openingHours` / `openNow` | `{ "monday": "8 AM–6 PM", ... }` |
| `latitude` / `longitude` | 52.5224, 13.3862 |
| `url` / `placeId` | Google Maps link and Place ID |
| `emails`, `phones`, `whatsapps`, `instagrams`, `facebooks`, `linkedIns`, `twitters`, `tiktoks`, `youtubes` | Optional (`scrapeContacts: true`) — extracted from each place's homepage, contact page and JSON-LD |
| `popularTimes`, `liveBusyness`, `typicalTimeSpent` | Optional (`includePopularTimes: true`) — hourly busyness per weekday (0–100) and dwell time |
| `changedFields` / `changes` | Optional (`trackChanges: true`) — exact before/after diff on monitored lists |

Full sample rows (including `popularTimes`) are in [sample-output.json](sample-output.json).

## Quick start

1. Create a free account at [apify.com](https://apify.com) and copy your API token from **Settings → API & Integrations**.
2. Pick an example:
   - [Python — basic CSV](python/run.py): saves places to `places.csv`.
   - [Python — exact radius + Popular Times + website contacts](python/popular_times_radius.py): queries a 2 km circle by coordinates and saves contacts and peak busyness to `places_enriched.csv`.
   - [JavaScript](javascript/run.mjs): prints places as JSON.
   - [n8n — basic Places to Google Sheets](n8n/workflow.json): import with **Workflows → Import from file**.
   - [n8n — Lead Gen with Website Emails, WhatsApp & Popular Times](n8n/lead-gen-emails-popular-times.json): filters prospects and writes emails, WhatsApp, socials and dwell time to Google Sheets.

### Python

```bash
pip install "apify-client>=3"
APIFY_TOKEN=your_token python python/run.py
# Or exact lat/lng radius + Popular Times + website emails/WhatsApp:
APIFY_TOKEN=your_token python python/popular_times_radius.py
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
  -d '{
    "searchStringsArray": ["coffee shop"],
    "latitude": 52.52,
    "longitude": 13.388,
    "radiusMeters": 2000,
    "maxCrawledPlacesPerSearch": 50,
    "scrapeContacts": true,
    "includePopularTimes": true
  }'
```

### AI agents (MCP)

Connect Claude, Cursor, Windsurf or any MCP client directly to this Actor:

```text
https://mcp.apify.com?tools=miskic/google-maps-scraper
```

## Input

| Field | What it does | Example |
|---|---|---|
| `searchStringsArray` | What to search for, one search per item | `["dentist", "gym"]` |
| `locationQuery` | City, region or country | `"Austin, Texas"` |
| `latitude` / `longitude` / `radiusMeters` | Exact coordinate search with radius filter (100–50,000 m) | `52.52`, `13.388`, `2000` |
| `maxCrawledPlacesPerSearch` | Places per search (up to 500 via automatic map-cell splitting) | `200` |
| `scrapeContacts` | Crawl each business website for emails, WhatsApp & social links ($1.50/1K sites read) | `true` |
| `includePopularTimes` | Fetch hourly weekday busyness, live busyness & typical time spent ($1.00/1K places) | `true` |
| `placeMinimumStars` / `placeMaximumStars` | Rating window (e.g. max `3.9` for reputation-management prospects) | `"4"` / `3.9` |
| `minReviewsCount` / `maxReviewsCount` | Review count window (e.g. max `30` for local SEO outreach) | `10` / `30` |
| `openState` | Live opening hours filter: `""`, `"now"` or `"24h"` | `"now"` |
| `website` | `allPlaces`, `withWebsite` or `withoutWebsite` | `"withoutWebsite"` |
| `skipClosedPlaces` | Drop temporarily or permanently closed places | `true` |
| `onlyNew` | Only places not returned by earlier runs with the same `monitorName` | `true` |
| `trackChanges` | Only new or changed places (returns `changedFields` + `changes`; unchanged cost $0) | `true` |
| `monitorName` | State key for `onlyNew` / `trackChanges` | `"berlin-cafes"` |

## Use cases

- **B2B lead lists with emails & WhatsApp:** search any category + city with `scrapeContacts: true` to pull emails, WhatsApp links and Instagram/LinkedIn company URLs directly from each site.
- **Web design & local SEO prospects:** filter by `"website": "withoutWebsite"` or combine `"placeMaximumStars": 3.9` with `"maxReviewsCount": 30`.
- **Site selection & foot-traffic analysis:** pass exact `latitude`/`longitude`/`radiusMeters` with `includePopularTimes: true` to compare peak hours and dwell time across competitors.
- **Competitor & territory monitoring:** schedule weekly runs with `trackChanges: true` to pay only for newly opened or changed listings.

## FAQ

**Is it cheaper than the Google Places API?** Places API bills per request and per field group, caps text search at 60
results and does not expose Popular Times or website emails. Here you pay $0.40 per 1,000 places with core fields included.

**How many places per search?** Up to 500 places per search term — once Google's initial ~120–220 results end, the Actor
automatically splits the area into smaller map cells to find the rest.

**Can I migrate from `compass/crawler-google-places`?** Yes. Core input fields (`searchStringsArray`, `locationQuery`,
`maxCrawledPlacesPerSearch`, `placeMinimumStars`, `website`, `skipClosedPlaces`) work out of the box. See the
[migration guide](https://ivanmiskicc.github.io/switch-from-compass-google-maps.html).

**Is scraping Google Maps legal?** It collects public business listings. Check the rules that apply to how you use the
data (for example GDPR for B2B outreach in the EU).

## Links

- [Google Maps Scraper API on Apify](https://apify.com/miskic/google-maps-scraper)
- [Migration guide from Compass Google Maps Scraper](https://ivanmiskicc.github.io/switch-from-compass-google-maps.html)
- [Google Maps Reviews Scraper API ($0.035/1K)](https://apify.com/miskic/google-maps-reviews-scraper)
- [Amazon Reviews Scraper examples](https://github.com/ivanmiskicc/amazon-reviews-scraper-examples)
- [Instagram Scraper examples](https://github.com/ivanmiskicc/instagram-scraper-examples)
- [Reddit Scraper examples](https://github.com/ivanmiskicc/reddit-scraper-examples)
- [All scrapers & docs](https://ivanmiskicc.github.io)

MIT licensed examples. Questions: open an issue.
