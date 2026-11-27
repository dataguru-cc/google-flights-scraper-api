"""Google Flights scraper API: DataGuru Python SDK example.

Runs DataGuru's Google Flights APIs and prints the JSON they return:
  - Google Flights Details: $0.0022 per successful request ($2.20 per 1,000)
  - Google Flights Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py google-flights-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def google_flights_details(dg):
    """Google Flights Details: Get specific flight details, airline contacts, emissions, and layover schedules on Google Flights."""
    return dg.call(
        "google-flights-details",
        flight_or_airline="Emirates",
        origin="Islamabad",
        destination="Dubai",
    )


def google_flights_search(dg):
    """Google Flights Search: Search flights between origin and destination on Google Flights with prices, airlines, schedules, and duration."""
    return dg.call(
        "google-flights-search",
        destination="Dubai",
        origin="Islamabad",
    )


EXAMPLES = {
    "google-flights-details": google_flights_details,
    "google-flights-search": google_flights_search,
}
DEFAULT = ['google-flights-details', 'google-flights-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
