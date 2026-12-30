# Google Flights Scraper API

Scrape Google Flights with a JSON API. This repo has working Python examples for DataGuru's Google Flights scraper APIs: Google Flights Details and Google Flights Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0039 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Google Flights APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Google Flights Details](#google-flights-details) | Get specific flight details, airline contacts, emissions, and layover schedules on Google Flights. | $0.0063 | [https://dataguru.cc/apis/google-flights-details/](https://dataguru.cc/apis/google-flights-details/) |
| [Google Flights Search](#google-flights-search) | Search flights between origin and destination on Google Flights with prices, airlines, schedules, and duration. | $0.0039 | [https://dataguru.cc/apis/google-flights-search/](https://dataguru.cc/apis/google-flights-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/google-flights-scraper-api.git
cd google-flights-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py google-flights-details
```

## Examples

Every example covers all 2 Google Flights APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O google-flights.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Google Flights Details

Get specific flight details, airline contacts, emissions, and layover schedules on Google Flights.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/details`
- Price: $0.0063 per successful request ($6.30 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-flights-details/
- Documentation: https://dataguru.cc/documentation/google-flights-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `date` | string | no | Departure date (YYYY-MM-DD or today) Default: `today`. |
| `destination` | string | yes | Arrival city or airport code |
| `flight_or_airline` | string | yes | Airline name or flight identifier, e.g. Emirates |
| `origin` | string | yes | Departure city or airport code |

**Response fields:** `flight_query`, `origin`, `origin_hub`, `destination`, `destination_hub`, `date`, `url`, `total_matched`, `message`, `flight_details`, `matched_flights`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google-flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"flight_or_airline": "Emirates", "origin": "Islamabad", "destination": "Dubai"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "flight_query": "Emirates",
  "origin": "Islamabad",
  "origin_hub": "ISB",
  "destination": "Dubai",
  "destination_hub": "DXB",
  "date": "2026-12-16",
  "url": "https://www.google.com/travel/flights?q=Emirates+flights+to+DXB+from+ISB+2026-12-16&hl=en&gl=us&curr=USD",
  "total_matched": 0,
  "flight_details": null,
  "matched_flights": [],
  "message": "There are no available flights for 2026-12-16.",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Flights Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Google Flights Search

Search flights between origin and destination on Google Flights with prices, airlines, schedules, and duration.

- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/search`
- Price: $0.0039 per successful request ($3.90 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/google-flights-search/
- Documentation: https://dataguru.cc/documentation/google-flights-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `date` | string | no | Flight departure date (YYYY-MM-DD or today/tomorrow) Default: `today`. |
| `destination` | string | yes | Arrival city or IATA airport code, e.g. Dubai, DXB, LHR |
| `origin` | string | yes | Departure city or IATA airport code, e.g. Islamabad, ISB, JFK |

**Response fields:** `origin`, `origin_hub`, `destination`, `destination_hub`, `date`, `url`, `total_flights`, `message`, `flights`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google-flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Dubai", "origin": "Islamabad"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "origin": "Islamabad",
  "origin_hub": "ISB",
  "destination": "Dubai",
  "destination_hub": "DXB",
  "date": "2026-12-16",
  "url": "https://www.google.com/travel/flights?q=Flights+to+DXB+from+ISB+2026-12-16&hl=en&gl=us&curr=USD",
  "total_flights": 5,
  "flights": [
    {
      "summary": "From 411 US dollars round trip total. Nonstop flight with Airblue. Leaves Islamabad International Airport at 12:40 AM on Wednesday, December 16 and arrives at Dubai International Airport at 3:25 AM on Wednesday, December 16. Total duration 3 hr 45 min.",
      "price": "411 US dollars",
      "stops": "Nonstop",
      "airline": "Airblue",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "12:40 AM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "3:25 AM",
      "arrival_date": "Wednesday, December 16",
      "duration": "3 hr 45 min",
      "delay": "On time",
      "layovers": [],
      "emissions": "159 kilograms. -27% emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "Airblue",
        "official_website": "https://www.airblue.com",
        "booking_url": "https://www.airblue.com/bookings",
        "customer_support": "+92 (51) 111-247-258"
      }
    },
    {
      "summary": "From 416 US dollars round trip total. Nonstop flight with Air Sial. Leaves Islamabad International Airport at 12:10 PM on Wednesday, December 16 and arrives at Dubai International Airport at 2:55 PM on Wednesday, December 16. Total duration 3 hr 45 min.",
      "price": "416 US dollars",
      "stops": "Nonstop",
      "airline": "Air Sial",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "12:10 PM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "2:55 PM",
      "arrival_date": "Wednesday, December 16",
      "duration": "3 hr 45 min",
      "delay": "On time",
      "layovers": [],
      "emissions": "203 kilograms. -7% emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "Air Sial",
        "official_website": "https://www.airsial.com",
        "booking_url": "https://www.airsial.com",
        "customer_support": "+92 (21) 111-247-742"
      }
    },
    {
      "summary": "From 696 US dollars round trip total. 1 stop flight with SalamAir and Oman Air. Leaves Islamabad International Airport at 4:05 AM on Wednesday, December 16 and arrives at Dubai International Airport at 10:00 AM on Wednesday, December 16. Total duration 6 hr 55 min.  Layover (1 of 1) is a 2 hr 30 min layover at Muscat International Airport in Muscat.",
      "price": "696 US dollars",
      "stops": "1 stop",
      "airline": "SalamAir and Oman Air",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "4:05 AM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "10:00 AM",
      "arrival_date": "Wednesday, December 16",
      "duration": "6 hr 55 min",
      "delay": "On time",
      "layovers": [
        "2 hr 30 min layover at Muscat International Airport in Muscat"
      ],
      "emissions": "219 kilograms. Average emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "SalamAir",
        "official_website": "https://www.salamair.com",
        "booking_url": "https://www.salamair.com",
        "customer_support": "+968 2427 2222"
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Flights Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
