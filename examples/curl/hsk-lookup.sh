#!/usr/bin/env bash
# Korea HSK Tariff & FTA Duty Lookup — no data.go.kr key needed (embedded 2026 tariff schedule).
# Usage: APIFY_TOKEN=apify_api_xxx ./hsk-lookup.sh
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN to your Apify API token}"

curl -sS -X POST \
  "https://api.apify.com/v2/acts/koreansumilim~korea-hsk-tariff-fta-lookup/run-sync-get-dataset-items?token=${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "hskCodes": ["8542.31-0000", "3304.99-0000"],
    "originCountries": ["US", "CN", "EU"],
    "customsValueUsd": 25000,
    "includeVat": true
  }' | python3 -m json.tool
