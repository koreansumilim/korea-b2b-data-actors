#!/usr/bin/env python3
"""KAMIS Korea Agricultural Prices — example (Apify Actor #2).

Runs in demoMode (free, illustrative rows, no data.go.kr key).
Set DATA_GO_KR_KEY to your own free data.go.kr 일반 인증키 and DEMO=0 for a live run.

Usage:
    APIFY_TOKEN=apify_api_xxx python kamis_prices.py
"""
import os

from apify_client import ApifyClient

ACTOR = "koreansumilim/kamis-korea-agri-prices"


def main() -> None:
    demo = os.environ.get("DEMO", "1") != "0"
    run_input = {
        "dataset": "recent",
        "items": ["napa cabbage", "apple", "onion"],
        "priceTypes": ["wholesale", "retail"],
        "maxItems": 20,
        "outputFormat": "json",
    }
    if demo:
        run_input["demoMode"] = True
    else:
        run_input["serviceKey"] = os.environ["DATA_GO_KR_KEY"]

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run = client.actor(ACTOR).call(run_input=run_input)

    print(f"run {run['id']} status={run['status']}")
    for item in client.dataset(run["defaultDatasetId"]).iterate_items():
        week = ((item.get("changes") or {}).get("week") or {}).get("pctChange")
        print(
            f"{item.get('item', ''):30} {item.get('category', ''):12} "
            f"{item.get('priceType', ''):10} {item.get('priceKrw')} KRW/{item.get('unitLabel')} "
            f"({item.get('date')}) 1w={week}%  sample={item.get('sample', False)}"
        )


if __name__ == "__main__":
    main()
