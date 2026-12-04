import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()


def extract_countries(api, key):
    response = requests.get(api, headers={"Authorization": "Bearer " + key})
    response = response.json()
    data = response["data"]
    col = ["name", "code", "capital", "population", "currency", "languages"]
    rows = []
    for country in data["objects"]:
        name = country["names"]["common"]
        code = country["codes"]["alpha_2"]
        capital = country["capitals"][0]["name"] if country["capitals"] else "N/A"
        population = country["population"]
        currency = country["currencies"][0]["name"] if country["currencies"] else "N/A"
        languages = (
            [language["name"] for language in country["languages"]]
            if country["languages"]
            else []
        )
        new_row = {
            "name": name,
            "code": code,
            "capital": capital,
            "population": population,
            "currency": currency,
            "languages": languages,
        }
        rows.append(new_row)

    df = pd.DataFrame(rows, columns=col)
    return df


print(extract_countries(os.getenv("COUNTRY_API_URL"), os.getenv("COUNTRY_API_KEY")))
