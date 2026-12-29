# Data sources & licensing

Every Actor in this hub is a thin, English-normalising wrapper around **public** data. This page lists where each dataset comes from and under what terms. Dataset IDs are data.go.kr IDs unless noted. Licences were checked on the data.go.kr dataset pages when each Actor was built (2026-12-27 ~ 2026-12-29 KST).

> Independent project — not affiliated with or endorsed by any of the agencies or organisers listed below. Figures are for reference; verify with the official source before acting.

## Summary

| # | Actor | Source(s) | Licence / terms |
|---:|---|---|---|
| 1 | `korea-hsk-tariff-fta-lookup` | data.go.kr **15051179** 관세청_품목번호별 관세율표 (2026-02-11 workbook, sheet `2.12`), **15049722** 관세청_HS부호, **15130660** 관세청_HS부호 단위별 품목명 — embedded in the Actor | 공공누리 제1유형 (출처표시) |
| 2 | `kamis-korea-agri-prices` | data.go.kr **15156063** 한국농수산식품유통공사_최근일자 도,소매가격정보, **15156064** 기간별 중도매인 가격정보 | 이용허락범위 제한 없음 |
| 3 | `korea-franchise-ftc-intel` | data.go.kr **15125467** 브랜드 목록, **15110241** 브랜드별 가맹점 현황, **15109828** 브랜드 개요 통계, **15110265** 창업 금액, **15125456** 가맹본부 재무정보, **15125463** 가맹본부 법 위반정보 | 이용허락범위 제한 없음 |
| 4 | `korea-trade-show-exhibitors` | Public exhibitor directories: `seoulfood.kotra.or.kr` (`fairOnline.do`, SEOUL FOOD 2024–2026), `imid.micehub-gov.com` (K-Display 2025–2026) | Public directory data; robots.txt allows; no personal data collected |
| 5 | `korea-kreach-chemical-lookup` | data.go.kr **15149420** 한국환경공단_화학물질 정보 조회 서비스 (KECO), **15149423** 한국환경공단_유독물GHS 정보 조회 서비스 | 이용허락범위 제한 없음 |
| 6 | `korea-customs-clearance-stats` | data.go.kr **15100475**, **15101609**, **15101612**, **15102108**, **15100476**, **15157908**, **15157941**, **15157901**, **15157909** (Korea Customs Service, 1220000 gateway) | 이용허락범위 제한 없음 |
| 7 | `korea-customs-exchange-rates` | data.go.kr **15101230** 관세청_관세환율정보(GW) | 이용허락범위 제한 없음 |
| 8 | `korea-port-airport-trade-stats` | data.go.kr **15101636** 항구·공항별, **15101643** 시도별, **15101633** 세관별 수출입실적 | 이용허락범위 제한 없음 |
| 9 | `korea-regional-trade-v2` | data.go.kr **15101641** 시도별 품목별, **15101639** 시도별 성질별 수출입실적 | 이용허락범위 제한 없음 |
| 10 | `korea-customs-continent-bloc-trade` | data.go.kr **15101630** 대륙별, **15101632** 경제권별, **15101634** 종류별 수출입실적 | 이용허락범위 제한 없음 |
| 11 | `korea-trade-show-exhibitors-v2` | Same directories as #4 plus `pis.micehub.com` (Preview in SEOUL 2025–2026, static HTML tables) and `elecskorea.org` (ELECS KOREA 2025–2026, static HTML tables) — 9 editions, 6,599 rows | Public directory data; robots.txt allows; no personal data collected |
| 12 | `korea-kreach-chemical-lookup-v2` | #5 sources plus data.go.kr **15072442** 화학물질안전원_화학물질안전관리정보 (exposure symptoms, XML), **15157612** 한국산업안전보건공단_물질안전보건자료 (KOSHA MSDS, XML) | 이용허락범위 제한 없음 |

## Notes per group

### #1 HSK tariff (file data, not Open API)

The 2026 tariff workbook is a **file dataset** downloaded from data.go.kr, not a live API. The Actor embeds a normalised snapshot (11,326 HSK codes · 380,216 rate lines; rate period 20260101–20261231). The official 관세율구분 code table was mapped to the UNI-PASS CLIP code names (`TRRT_TPCD`). FTA rates apply only with a valid certificate of origin and a claim at import; HSK classification itself is not provided. The tariff schedule is refreshed about once a year — check the data.go.kr page for the next revision.

### #2 KAMIS

Only the data.go.kr Open API is used. KAMIS's website price reports (PDF/HWPX on kamis.or.kr) are published under 공공누리 "출처표시 + 상업적이용금지" and are **not** used. The API is free, auto-approved and allows 10,000 calls/day per dataset on a developer key.

### #3 FTC franchise disclosure

The FTC publishes the disclosure data as Open APIs. Financial figures in the HQ finance dataset are published as ~5% range values, not exact numbers. Foreign-headquartered franchisors are not included (the FTC registry is Korean-HQ based). Industry and brand English names are convenience translations, not official English.

### #4 / #11 Trade-show exhibitor directories

Only publicly listed exhibitor directories are read. The sanitizer strips CEO/contact names, business registration numbers and emails; mobile numbers are masked; the `phone` field keeps only Korean landline business numbers (02/031–064/1588/1899). Snapshots are stored with SHA-256 manifests in the Actor builds. Website/phone details come from the exhibitor's own directory entry.

### #5 / #12 K-REACH, GHS, NICS and KOSHA MSDS

Only the data.go.kr Open APIs are called — never the KECO/NICS/KOSHA websites. K-REACH classification and GHS come from two separate datasets (a substance may be in one and not the other). NICS exposure-symptom text and KOSHA MSDS text are Korean only (official text is Korean; the Actors do not machine-translate). The absence of a substance from a registry does not mean it is unregulated.

### #6–#10 Korea Customs Service statistics

All come from the Korea Customs Service 1220000 gateway on data.go.kr. Each Actor bundles the datasets it needs; a run needs a free data.go.kr service key with an application (활용신청) for each dataset used. Values are as published by Korea Customs (USD; #10's kind report also carries KRW). Province and economic-bloc breakdowns overlap (e.g. EU ⊂ OECD) — do not sum them.

## How to rebuild

Each Actor's own README/DATA_SOURCES (in the Actor source, not this repo) documents the rebuild steps and records the raw evidence files (page HTML/MD, Swagger JSON, catalogue JSON, SHA-256 manifests) captured when the Actor was built.
