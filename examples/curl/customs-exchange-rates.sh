#!/usr/bin/env bash
# Korea Customs Exchange Rates — demoMode run (illustrative rows, sample:true, nothing charged).
# For a live run replace "demoMode": true with "serviceKey": "YOUR_DATA_GO_KR_KEY".
# Usage: APIFY_TOKEN=apify_api_xxx ./customs-exchange-rates.sh
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN to your Apify API token}"

curl -sS -X POST \
  "https://api.apify.com/v2/acts/koreansumilim~korea-customs-exchange-rates/run-sync-get-dataset-items?token=${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "demoMode": true,
    "tradeDirection": "import",
    "currencies": ["USD", "EUR", "CNY", "JPY"],
    "maxItems": 20
  }' | python3 -m json.tool
