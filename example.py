"""HKTDC Sourcing search -> CSV + a supplier shortlist.

Runs the HKTDC Sourcing Scraper actor on Apify (https://apify.com/rel8ble/hktdc-sourcing-scraper)
for one or more keywords, saves one row per product to hktdc_products.csv and prints a
price summary plus the verified suppliers found.

Usage:
    pip install -r requirements.txt
    export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
    python example.py
    python example.py "led light" "phone case"
"""
import csv
import os
import statistics
import sys

from apify_client import ApifyClient

ACTOR_ID = "rel8ble/hktdc-sourcing-scraper"
COLUMNS = [
    "searchTerm", "productName", "currency", "priceMin", "priceMax", "priceUnit", "leadTime",
    "supplierName", "supplierCountry", "verifiedLevel", "isHktdcExhibitor", "productUrl", "supplierUrl",
]


def main():
    terms = sys.argv[1:] or ["led light"]
    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTOR_ID).call(run_input={"searchTerms": terms, "maxResultsPerSearch": 20})
    rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())

    with open("hktdc_products.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved {len(rows)} products to hktdc_products.csv")

    prices = [r["priceMin"] for r in rows if r.get("priceMin") is not None]
    if prices:
        print(f"Priced {len(prices)}/{len(rows)} | median low price {statistics.median(prices):g}")

    verified = sorted({r["supplierName"] for r in rows if r.get("verifiedLevel") and r.get("supplierName")})
    print(f"Verified suppliers ({len(verified)}):")
    for name in verified:
        print(" -", name)


if __name__ == "__main__":
    main()
