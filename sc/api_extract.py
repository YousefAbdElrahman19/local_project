
import requests
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()


def extract_countries(api, key):
    offset = 0
    limit = 25

    all_records = []

    while True:

        response = requests.get(
            api,
            headers={"Authorization": f"Bearer {key}"},
            params={
                "offset": offset,
                "limit": limit
            },
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        data = result["data"]

        records = data["objects"]
        meta = data["meta"]

        all_records.extend(records)

        print(
            f"Offset: {meta['offset']} | "
            f"Count: {meta['count']} | "
            f"Total extracted: {len(all_records)}"
        )

        if not meta["more"] :
            break

        offset += meta["count"]

    return all_records


