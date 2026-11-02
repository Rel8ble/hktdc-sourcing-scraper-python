# HKTDC Sourcing scraper in Python: Hong Kong supplier and product data to JSON / CSV

HKTDC Sourcing scraper Python tutorial: search [sourcing.hktdc.com](https://sourcing.hktdc.com) by keyword and get one clean JSON row per product with prices, lead time, supplier name, country, verification level and exhibitor status.

> I built this actor; it's a paid tool on Apify ([HKTDC Sourcing Scraper](https://apify.com/rel8ble/hktdc-sourcing-scraper), $1.50 per 1,000 results). This repo is a free, MIT-licensed example of how to call it from Python.

Who this is for: sourcing and procurement teams building supplier shortlists, and importers comparing prices across Hong Kong and China suppliers.

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>   # Windows: set APIFY_TOKEN=...
python example.py "led light" "phone case"
```

Get your token at https://console.apify.com/settings/integrations. The script writes `hktdc_products.csv` and prints a price summary plus the verified suppliers.

## Useful inputs

| Field | What it does |
|---|---|
| `searchTerms` | Keywords to search |
| `maxResultsPerSearch` | Products per keyword (default 20) |
| `scrapeProductDetails`, `scrapeSupplierProfiles` | Add product page and supplier profile data (both on by default) |
| `uniqueSuppliers` | One row per supplier |
| `verifiedOnly`, `exhibitorsOnly`, `manufacturersOnly` | Narrow the suppliers |
| `supplierCountries`, `minYearsInBusiness` | Supplier filters |
| `onlyWithPrice`, `maxPrice`, `maxMoq` | Product filters |

## Real output

One trimmed row from the actor's own sample (50 rows, 28 priced, 6 verified suppliers):

```json
{
  "productName": "Led wall lamp",
  "currency": "USD",
  "priceMin": 10.5,
  "priceMax": 12.6,
  "priceUnit": "piece(s)",
  "leadTime": "45 days",
  "supplierName": "Hongkong Shining Lighting Co., Limited",
  "supplierCountry": "Hong Kong",
  "verifiedLevel": "gold",
  "isHktdcExhibitor": true,
  "productUrl": "https://sourcing.hktdc.com/en/Product-Detail/Led-wall-lamp-1Z03PVBQJ"
}
```

## Limits

Many listings show no MOQ or price, so those fields can be null. Failed requests are never charged.

Store page: https://apify.com/rel8ble/hktdc-sourcing-scraper

Need a custom scraper or a ready dataset? Hire me on Fiverr: https://www.fiverr.com/rel8ble
