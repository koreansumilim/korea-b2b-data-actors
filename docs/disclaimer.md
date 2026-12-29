# Disclaimer

## Independence

This repository and the Actors listed in it are an **independent project** by Sumi Lim (@koreansumilim, Seoul Local Lab).

They are **not affiliated with, endorsed by, sponsored by or connected to** any of the following, among others:

- Korea Customs Service (관세청) and UNI-PASS
- Korea Agro-Fisheries & Food Trade Corporation (KAMIS, 한국농수산식품유통공사)
- Korea Fair Trade Commission (공정거래위원회)
- Korea Environment Corporation (한국환경공단, KECO), National Institute of Chemical Safety (화학물질안전원, NICS), Korea Occupational Safety and Health Agency (한국산업안전보건공단, KOSHA), Ministry of Environment
- data.go.kr / 공공데이터포털
- KOTRA, MICE Hub, Preview in SEOUL, ELECS KOREA / KOEMA or any trade-show organiser

All agency names, dataset names and trade-show names are used only to describe where the data comes from.

## Not advice

Everything produced by these Actors is **reference information**. It is **not** legal, customs, tax, import/export, investment, accounting or compliance advice.

- Tariff rates and FTA rates must be verified with the Korea Customs Service (UNI-PASS) and a licensed customs broker; FTA rates require a valid certificate of origin and a claim at import. HSK classification is not provided.
- MSP/exchange rates, trade statistics and provisional 10-day figures are as published by Korea Customs Service and may be revised; they are not a basis for accounting or customs valuation.
- Franchise disclosure figures are as published by the FTC; HQ financials are range values; the absence of a violation entry does not mean there was none.
- Chemical classifications, GHS and MSDS data are as published by KECO/NICS/KOSHA and are Korean-only; **the absence of a substance from a registry does not mean it is not regulated**. Compliance obligations belong to the manufacturer/importer.

## Demo data

Every `sample: true` row from `demoMode: true` (and most CSV files in `samples/` of this repo) is **fictional illustrative data** built from the official API schema. Brand names, companies, prices, trade figures, exchange rates and substances are made up and are not real records. The one exception is `samples/hsk-tariff-sample.csv`, which is cut from the official 2026 Korea Customs tariff schedule.

## Personal data

None of the Actors collect personal data. Trade-show directories: CEO/contact names, business registration numbers and emails are stripped; mobile numbers are masked; only Korean landline business numbers are kept where the directory publishes them.

## Licence of this repository

Code, normalisation maps, documentation and sample files: **MIT** (see `LICENSE`). The underlying data remains subject to its source terms — mostly 공공누리 제1유형 (KOGL Type 1) or "이용허락범위 제한 없음" (no restriction on use), with attribution to the publishing agency. See `docs/data-sources.md`.
