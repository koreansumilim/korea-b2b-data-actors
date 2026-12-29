#!/usr/bin/env python3
"""Korea Franchise Brand Intel (FTC) — example (Apify Actor #3).

Benchmark a few Korean franchise brands (or an industry ranking).
Runs in demoMode (free, fictional brands) unless DEMO=0 and DATA_GO_KR_KEY are set.

Usage:
    APIFY_TOKEN=apify_api_xxx python franchisor_benchmark.py
"""
import os

from apify_client import ApifyClient

ACTOR = "koreansumilim/korea-franchise-ftc-intel"


def main() -> None:
    demo = os.environ.get("DEMO", "1") != "0"
    run_input = {
        "brands": ["교촌", "Paris Baguette", "BBQ"],
        "years": [2024],
        "maxResults": 25,
        "outputFormat": "json",
    }
    if demo:
        run_input = {"demoMode": True, "outputFormat": "json"}
    else:
        run_input["serviceKey"] = os.environ["DATA_GO_KR_KEY"]

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTOR).call(run_input=run_input)

    print(f"run {run['id']} status={run['status']}")
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        stores = item.get("stores") or {}
        sales = item.get("sales") or {}
        startup = item.get("startupCost") or {}
        print(
            f"{item.get('year')}  {str(item.get('brandNameEn')):20} {str(item.get('industryMinorEn')):14} "
            f"stores={stores.get('franchiseStores')} avgSales={sales.get('avgAnnualKrw')} "
            f"startup={startup.get('totalKrw')}"
        )


if __name__ == "__main__":
    main()
