# Pricing (Pay Per Event)

Apify charges **per returned dataset item** (Pay Per Event, PPE) — no monthly fee. Prices below are the designed PPE prices in USD; the live price is always the one shown on each Actor's Apify Store page.

| # | Actor | `actor-start` (once per successful live run) | Per-item event | Per item | Min. spend (approx.) | data.go.kr key |
|---:|---|---:|---|---:|---:|---|
| 1 | `korea-hsk-tariff-fta-lookup` | $0.01 | `lookup` | $0.005 | $0.015 | not needed (embedded schedule) |
| 2 | `kamis-korea-agri-prices` | $0.01 | `price-record` | $0.005 | $0.015 | BYOK |
| 3 | `korea-franchise-ftc-intel` | $0.01 | `brand-record` | $0.005 | $0.015 | BYOK |
| 4 | `korea-trade-show-exhibitors` | $0.02 | `exhibitor-record` | $0.005 | $0.025 | not needed |
| 5 | `korea-kreach-chemical-lookup` | $0.02 | `substance-record` | $0.008 | $0.028 | BYOK |
| 6 | `korea-customs-clearance-stats` | $0.02 | `trade-record` | $0.004 | $0.024 | BYOK |
| 7 | `korea-customs-exchange-rates` | $0.02 | `exchange-rate-record` | $0.003 | $0.023 | BYOK |
| 8 | `korea-port-airport-trade-stats` | $0.02 | `trade-record` | $0.004 | $0.024 | BYOK |
| 9 | `korea-regional-trade-v2` | $0.02 | `trade-record` | $0.004 | $0.024 | BYOK |
| 10 | `korea-customs-continent-bloc-trade` | $0.02 | `trade-record` | $0.004 | $0.024 | BYOK |
| 11 | `korea-trade-show-exhibitors-v2` | $0.02 | `exhibitor-record` | $0.005 | $0.025 | not needed |
| 12 | `korea-kreach-chemical-lookup-v2` | $0.02 | `substance-record` | $0.01 | $0.03 | BYOK |

`Min. spend` is the Apify per-run spend limit you should set so a small run is not rejected: `actor-start` + one item. Apify's account-level billing applies on top of product cost.

## What is NOT charged

- `demoMode: true` runs (built-in illustrative rows, no source API call).
- Input validation errors, source API errors (bad key, quota) and zero-match runs.
- Secondary lookups that fail or are missing (e.g. #5 GHS data unavailable → the record is still returned, charged once per substance).

## BYOK (bring your own key)

From #2 onward a live run needs **your own free data.go.kr 일반 인증키** (`serviceKey`). You apply for each dataset on data.go.kr (활용신청 — free, auto-approved for developers). Developer quotas are typically 10,000 calls/day per dataset; #12's NICS dataset is 5,000 calls/day and its KOSHA MSDS dataset is 2,000 calls/day (a default #12 run makes ~175 calls). The Actors never store or log your key.

## Rough run costs

- #1: 20 lookups (10 HSK × 2 origins) = $0.01 + 20 × $0.005 = **$0.11**
- #2: 50 price records = $0.01 + $0.25 = **$0.26**
- #3: 25 brand-years = $0.01 + $0.125 = **$0.135**
- #4 / #11: 50 exhibitor rows = $0.02 + $0.25 = **$0.27**
- #6: 100 trade records = $0.02 + $0.40 = **$0.42**
- #7: 20 exchange-rate rows = $0.02 + $0.06 = **$0.08**
- #12: 25 substance records = $0.02 + $0.25 = **$0.27**
