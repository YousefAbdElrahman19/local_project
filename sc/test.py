
import requests
import os
from dotenv import load_dotenv

load_dotenv()

api = os.getenv("COUNTRY_API_URL")
key = os.getenv("COUNTRY_API_KEY")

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

    # Extract countries and metadata
    data = result["data"]

    records = data["objects"]
    meta = data["meta"]

    # Add current page to all records
    all_records.extend(records)

    print(
        f"Offset: {meta['offset']} | "
        f"Count: {meta['count']} | "
        f"Total extracted: {len(all_records)}"
    )

    # Check if another page exists
    if not meta["more"]:
        break

    # Move to next page
    offset += meta["count"]

print("\nExtraction completed!")
print(f"Total countries extracted: {len(all_records)}")

# Inspect first country
if all_records:
    print(all_records[0]["names"]["common"])
    for i in range(254):
        print(all_records[i]["names"]["common"])