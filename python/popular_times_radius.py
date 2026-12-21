# Searches Google Maps inside an exact lat/lng radius with website contacts and Popular Times.
# Usage: pip install "apify-client>=3" && APIFY_TOKEN=your_token python python/popular_times_radius.py
import csv
import os

from apify_client import ApifyClient


def peak_busyness(popular_times):
    if not isinstance(popular_times, dict):
        return ""
    best = None
    for day, hours in popular_times.items():
        for slot in hours or []:
            score = slot.get("busynessScore", 0)
            if best is None or score > best[0]:
                best = (score, f"{day.capitalize()} {slot.get('time')} ({score}%)")
    return best[1] if best else ""


client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("miskic/google-maps-scraper").call(run_input={
    "searchStringsArray": ["coffee shop"],
    "latitude": 52.5200,
    "longitude": 13.3880,
    "radiusMeters": 2000,
    "maxCrawledPlacesPerSearch": 25,
    "scrapeContacts": True,
    "includePopularTimes": True,
})

rows = []
for place in client.dataset(run.default_dataset_id).iterate_items():
    rows.append({
        "title": place.get("title"),
        "address": place.get("address"),
        "rating": place.get("rating"),
        "reviewsCount": place.get("reviewsCount"),
        "phone": place.get("phone"),
        "website": place.get("website"),
        "emails": ", ".join(place.get("emails") or []),
        "whatsapps": ", ".join(place.get("whatsapps") or []),
        "instagrams": ", ".join(place.get("instagrams") or []),
        "typicalTimeSpent": place.get("typicalTimeSpent") or "",
        "peakBusyness": peak_busyness(place.get("popularTimes")),
        "url": place.get("url"),
    })

fields = [
    "title", "address", "rating", "reviewsCount", "phone", "website",
    "emails", "whatsapps", "instagrams", "typicalTimeSpent", "peakBusyness", "url",
]
with open("places_enriched.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print(f"Saved {len(rows)} enriched places to places_enriched.csv")
