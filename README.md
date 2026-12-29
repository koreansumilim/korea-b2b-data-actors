# Korea B2B Data Actors

**Korean government open data (data.go.kr, Korea Customs Service, KAMIS, FTC, KECO/NICS/KOSHA) — turned into clean, English-labelled Apify Actors.**

[![Apify](https://img.shields.io/badge/Apify-koreansumilim-ff9013)](https://apify.com/koreansumilim)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Data: Korean open data](https://img.shields.io/badge/Data-data.go.kr%20open%20data-2b6cb0)](docs/data-sources.md)

If you source from, sell to, research or build tools for South Korea, the official numbers are all public — but they are Korean-only, split across dozens of XML APIs, coded with Korean field names and gated behind a free data.go.kr service key.

These small **Apify Actors** do the boring part: fetch the official data, normalise it into English-labelled JSON/CSV, handle the code tables (HSK, continents, economic blocs, GHS, franchise industries), and let you try them **without a key** using `demoMode` (built-in illustrative rows — #2 onward).

> Independent project, **not affiliated with or endorsed by** the Korea Customs Service, KAMIS, the Korea Fair Trade Commission, KECO, NICS, KOSHA or data.go.kr. Reference information only — not legal, customs, tax, investment or compliance advice.

---

## Actors

| # | Actor | What it answers | Official source | Price (PPE) | Status (2026-12-29) |
|---:|---|---|---|---|---|
| 1 | **[Korea HSK Tariff & FTA Duty Lookup](https://apify.com/koreansumilim/korea-hsk-tariff-fta-lookup)** | Import duty for any 10-digit HSK code by origin country — basic, WTO, FTA (KORUS, Korea–EU, Korea–China, RCEP…), duty + VAT estimate | Korea Customs Service tariff schedule (embedded: 11,326 HSK · 380,216 rate lines) | `actor-start` $0.01 + `lookup` $0.005 | ✅ Live |
| 2 | **[KAMIS Korea Agricultural Prices](https://apify.com/koreansumilim/kamis-korea-agri-prices)** | Daily wholesale & retail prices for 136 Korean agricultural, livestock and seafood items, with 1d/1w/1m/1y comparisons | KAMIS (data.go.kr 15156063, 15156064) | `actor-start` $0.01 + `price-record` $0.005 | ✅ Live |
| 3 | **[Korea Franchise Brand Intel (FTC)](https://apify.com/koreansumilim/korea-franchise-ftc-intel)** | Store counts, openings/closures, average sales, startup costs, HQ financials & violations for 10,000+ Korean franchise brands | Korea Fair Trade Commission franchise disclosure API (6 datasets) | `actor-start` $0.01 + `brand-record` $0.005 | ✅ Live |
| 4 | **[korea-trade-show-exhibitors](https://apify.com/koreansumilim/korea-trade-show-exhibitors)** | English exhibitor lead lists — SEOUL FOOD, K-Display (one row per exhibitor: company, country, booth, sector, website, phone) | micehub public exhibitor directories | `actor-start` $0.02 + `exhibitor-record` $0.005 | 🚀 Listing pending (public page live, store listing in review) |
| 5 | `korea-kreach-chemical-lookup` | Is this CAS/KE number an existing chemical? K-REACH classification + GHS signal word, pictograms, H-codes | KECO chemical registry (15149420) + toxic-substance GHS (15149423) | `actor-start` $0.02 + `substance-record` $0.008 | 🔒 Private — uploaded & priced, publishing queued |
| 6 | `korea-customs-clearance-stats` | Monthly trade by HS code × country, plus 10-day provisional exports/imports | Korea Customs Service (9 datasets, data.go.kr) | `actor-start` $0.02 + `trade-record` $0.004 | 🔒 Private — uploaded & priced, publishing queued |
| 7 | `korea-customs-exchange-rates` | Statutory weekly customs exchange rate (관세환율) — import/export, ~58 currencies, Sunday–Saturday | Korea Customs Service 15101230 | `actor-start` $0.02 + `exchange-rate-record` $0.003 | 🔒 Private — uploaded & priced, publishing queued |
| 8 | `korea-port-airport-trade-stats` | Trade by port/airport (81), province (18) and customs office (48) | Korea Customs Service (15101636, 15101643, 15101633) | `actor-start` $0.02 + `trade-record` $0.004 | 🔒 Private — uploaded & priced, publishing queued |
| 9 | `korea-regional-trade-v2` | Trade by province × HS 2-digit chapter, province × commodity-nature class | Korea Customs Service (15101641, 15101639) | `actor-start` $0.02 + `trade-record` $0.004 | 🔒 Private — uploaded & priced, publishing queued |
| 10 | `korea-customs-continent-bloc-trade` | Trade by continent (9), economic bloc (14) and trade kind (40) | Korea Customs Service (15101630/32/34) | `actor-start` $0.02 + `trade-record` $0.004 | 🔒 Private — uploaded & priced, publishing queued |
| 11 | **[korea-trade-show-exhibitors-v2](https://apify.com/koreansumilim/korea-trade-show-exhibitors-v2)** | 9 event-editions across 4 shows (SEOUL FOOD, K-Display, Preview in SEOUL, ELECS KOREA) — 6,599 exhibitor rows | micehub + elecskorea.org public directories | `actor-start` $0.02 + `exhibitor-record` $0.005 | 🚀 Listing pending (public page live, store listing in review) |
| 12 | `korea-kreach-chemical-lookup-v2` | One record per substance: K-REACH registry + GHS + NICS exposure symptoms + KOSHA MSDS sections | KECO + NICS + KOSHA (4 APIs) | `actor-start` $0.02 + `substance-record` $0.01 | 🛠 Local-ready — built & tested, not uploaded yet |

> **Status in plain words.** #1–#3 are live on the Apify Store. #4 and #11 are public (`isPublic=true`, public store page returns HTTP 200) with their store listing in Apify review. #5–#10 are uploaded to Apify, built, demo-run and priced, but `isPublic=false`: Apify's monthly publication limit (5 new public Actors per 30 days) is used up by #1–#4 and #11 — the next slots open around **2027-01-26** (earlier if a published Actor sees paid usage). #12 is built and tested locally and not uploaded yet. **Actor links for #5–#12 will be added here as each one goes public**; until then, their `demoMode` data is in [`samples/`](samples/).
>
> Every Actor from #2 on supports `demoMode: true` → built-in illustrative rows (`sample: true`, fictional figures, no key, nothing charged). #1 has no demo flag: it answers from the embedded official 2026 tariff schedule with no API key. `actors.json` in this repo is the machine-readable status list.

---

## Quick start

### A. Try without a data.go.kr key (free)

**#1 — Korea HSK Tariff & FTA Duty Lookup** runs on the embedded 2026 tariff schedule; any Apify token works and no data.go.kr key is needed:

```bash
curl -X POST "https://api.apify.com/v2/acts/koreansumilim~korea-hsk-tariff-fta-lookup/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"hskCodes":["8542.31-0000"],"originCountries":["US"],"customsValueUsd":25000}'
```

**#2 onward — `demoMode: true`** returns the Actor's built-in illustrative rows (`sample: true`, fictional figures). No data.go.kr key, no API call to the source, nothing charged:

```bash
curl -X POST "https://api.apify.com/v2/acts/koreansumilim~kamis-korea-agri-prices/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"demoMode":true,"dataset":"recent","maxItems":5}'
```

> `demoMode` is callable now for the live / listing-pending Actors (#2–#4, #11). For #5–#10 and #12 it works the same way once each Actor is published.

### B. Run with your own free data.go.kr key (BYOK, #2 onward)

1. Sign in at <https://www.data.go.kr> and apply for the dataset (활용신청 — free, auto-approved for developers; some datasets need a separate application each).
2. Copy your **일반 인증키** (Encoding or Decoding) into `serviceKey`.
3. Run. The Actor never stores your key.

```json
{
  "serviceKey": "YOUR_DATA_GO_KR_KEY",
  "maxItems": 50
}
```

### C. Python (`apify-client`)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")

run = client.actor("koreansumilim/korea-hsk-tariff-fta-lookup").call(
    run_input={
        "hskCodes": ["8542.31-0000", "3304.99-0000"],
        "originCountries": ["US", "EU"],
        "customsValueUsd": 25000,
    }
)

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["hsk"], item["nameEn"], item["lowestRatePct"], item["estimate"])
```

More runnable snippets: [`examples/python/`](examples/python/) and [`examples/curl/`](examples/curl/).

---

## Sample data (free CSVs in this repo)

No key? Browse one small sample per dataset in [`samples/`](samples/):

| File | Rows | Columns (head) |
|---|---:|---|
| [`samples/hsk-tariff-sample.csv`](samples/hsk-tariff-sample.csv) | 20 | `hsk, nameEn, originName, basicRatePct, wtoRatePct, lowestRatePct, applicableFtaAgreements` |
| [`samples/kamis-agri-prices-sample.csv`](samples/kamis-agri-prices-sample.csv) | 18 | `itemNameEn, category, market, price, unit, date, change1w` |
| [`samples/franchise-ftc-sample.csv`](samples/franchise-ftc-sample.csv) | 4 | `brandNameEn, industryEn, storeCount, avgSalesKrw, startupCostKrw, year` |
| [`samples/customs-clearance-stats-sample.csv`](samples/customs-clearance-stats-sample.csv) | 20 | `recordType, period, hsk, countryNameEn, tradeDirection, exportUsd, importUsd, tradeBalanceUsd, valueUsd, totalValueUsd` |
| [`samples/customs-exchange-rates-sample.csv`](samples/customs-exchange-rates-sample.csv) | 20 | `appliedFrom, appliedTo, currencyCode, tradeDirection, rateKrw` |
| [`samples/port-airport-trade-sample.csv`](samples/port-airport-trade-sample.csv) | 20 | `recordType, period, entityNameEn, portNameEn, sidoNameEn, customsOfficeNameEn, exportValueUsd, importValueUsd, tradeBalanceUsd` |
| [`samples/regional-trade-sample.csv`](samples/regional-trade-sample.csv) | 20 | `recordType, period, sidoNameEn, hsCode, hsNameEn, natureNameEn, direction, exportValueUsd, importValueUsd` |
| [`samples/continent-bloc-trade-sample.csv`](samples/continent-bloc-trade-sample.csv) | 20 | `recordType, period, dimension, entityNameEn, direction, exportValueUsd, importValueUsd, tradeBalanceUsd, valueUsd` |
| [`samples/trade-show-exhibitors-sample.csv`](samples/trade-show-exhibitors-sample.csv) | 8 | `eventName, companyNameEn, country, booth, sector, website` |
| [`samples/kreach-chemical-sample.csv`](samples/kreach-chemical-sample.csv) | 4 | `cas, keNumber, nameEn, signalWord, pictograms, hCodes` |

> **What these files are.** `hsk-tariff-sample.csv` is a 20-row cut of the **official** 2026 Korea Customs tariff schedule embedded in Actor #1 (data.go.kr 15051179 / 15049722 / 15130660, 공공누리 제1유형). All other files are **`demoMode: true` rows** (`sample: true`) — fictional illustrative records generated by each Actor's built-in demo dataset, **not** live API responses and **not** real figures (brand names, companies, prices, trade values and substances are made up). `change1w` is the week-over-week price change in percent (`changes.week.pctChange`). No personal data is included. Run the Actor for real figures, and check the official source before acting on them.

---

## Data sources & licensing

- Data comes from **data.go.kr Open APIs** published by Korean public agencies (Korea Customs Service 관세청, KAMIS 한국농수산식품유통공사, Korea Fair Trade Commission 공정거래위원회, Korea Environment Corporation 한국환경공단, NICS 화학물질안전원, KOSHA 한국산업안전보건공단, Korea Customs Service HSK schedule) and from **public trade-show exhibitor directories** (seoulfood.kotra.or.kr, micehub-gov.com, pis.micehub.com, elecskorea.org — robots.txt allows crawling; no personal data is collected).
- Most datasets are **공공누리 제1유형 (KOGL Type 1)** or **이용허락범위 제한 없음** (no restriction on use) — free to use with attribution. See [`docs/data-sources.md`](docs/data-sources.md) for each dataset ID and licence.
- Our code, normalisation maps and sample files are **MIT** (see [`LICENSE`](LICENSE)). The underlying data stays subject to its source terms.
- This repo is **independent**. It is not affiliated with or endorsed by any Korean government agency or trade-show organiser. Figures are for reference — verify with the official source before filing, importing, investing or making compliance decisions. See [`docs/disclaimer.md`](docs/disclaimer.md).

---

## Pricing philosophy

- **Pay Per Event** — you pay per returned record, not per month. See [`docs/pricing.md`](docs/pricing.md) for the full table.
- `actor-start`: $0.01–$0.02 once per successful live run.
- `lookup` / `record`: $0.003–$0.01 per dataset item.
- **BYOK** (#2 onward) — your data.go.kr service key is free (developer tier: up to 10,000 calls/day per dataset; NICS 5,000/day and KOSHA MSDS 2,000/day for #12); the Actor never stores it.
- Demo runs, input errors, source API errors and zero-match runs are **not charged**.
- **No LLM calls, no browser, no proxy** — deterministic code, tiny memory (256 MB), fast runs.

---

## Contributing / requests

- Open an **issue** for bugs, a new dataset you want, or a field that should be in English.
- Pull requests for better English labels, aliases or extra datasets are welcome.
- Please don't add personal data or scraped content that isn't public open data.

## Roadmap

- [ ] MCP-ready tool descriptions for every Actor (Apify MCP) — #1 is already designed for one-call lookups
- [ ] `korea-customs-10day-provisional` quick chart examples
- [ ] Excel export helper for K-REACH + MSDS packs
- [ ] Add 2027 data.go.kr dataset revisions
- [ ] Publish #5–#10 as the Apify publication slots open (from ~2027-01-26) and upload #12

---

*Built by [Sumi Lim (@koreansumilim)](https://apify.com/koreansumilim) — Seoul Local Lab. More tools: <https://koreansumilim.github.io/>*
