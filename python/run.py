# Searches Google Maps and saves the places to places.csv.
# Usage: pip install "apify-client>=3" && APIFY_TOKEN=your_token python python/run.py
import csv
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("miskic/google-maps-scraper").call(run_input={
    "searchStringsArray": ["coffee shop"],
    "locationQuery": "Berlin, Germany",
    "maxCrawledPlacesPerSearch": 50,
})

places = list(client.dataset(run.default_dataset_id).iterate_items())
fields = ["title", "category", "address", "phone", "website", "rating", "reviewsCount", "url"]
with open("places.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(places)
print(f"Saved {len(places)} places to places.csv")
