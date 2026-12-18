// Searches Google Maps and prints the places as JSON.
// Usage: npm install apify-client && APIFY_TOKEN=your_token node javascript/run.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('miskic/google-maps-scraper').call({
    searchStringsArray: ['coffee shop'],
    locationQuery: 'Berlin, Germany',
    maxCrawledPlacesPerSearch: 50,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const place of items) {
    console.log(JSON.stringify({ name: place.title, phone: place.phone, website: place.website, rating: place.rating }));
}
console.log(`${items.length} places`);
