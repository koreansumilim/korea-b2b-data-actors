#!/usr/bin/env python3
"""Korea HSK Tariff & FTA Duty Lookup — example (Apify Actor #1).

No data.go.kr key is needed: the Actor answers from the embedded 2026 tariff schedule.

Usage:
    APIFY_TOKEN=apify_api_xxx python hsk_lookup.py 8542.31-0000 3304.99-0000
"""
import os
import sys

from apify_client import ApifyClient

ACTOR = "koreansumilim/korea-hsk-tariff-fta-lookup"


def main() -> None:
    codes = sys.argv[1:] or ["8542.31-0000", "3304.99-0000", "6109.10-1000"]
    client = ApifyClient(os.environ["APIFY_TOKEN"])

    run = client.actor(ACTOR).call(
        run_input={
            "hskCodes": codes,
            "originCountries": ["US", "CN", "EU"],
            "customsValueUsd": 25000,
            "includeVat": True,
            "outputFormat": "json",
        }
    )

    print(f"run {run['id']} status={run['status']} dataset={run['defaultDatasetId']}")
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        est = item.get("estimate") or {}
        print(
            f"{item.get('hskFormatted', ''):14} {item.get('originName', ''):16} "
            f"basic={item.get('basicRatePct')} wto={item.get('wtoRatePct')} "
            f"lowest={item.get('lowestRatePct')}  "
            f"FTA={'; '.join(item.get('applicableFtaAgreements') or []) or '-'}  "
            f"duty=${est.get('estimatedDutyUsd')}"
        )


if __name__ == "__main__":
    main()
