
import pandas as pd

def transform_countries(data):

    countries_data = []

    for row in data:

        names = row.get("names") or {}
        codes = row.get("codes") or {}
        area = row.get("area") or {}
        coordinates = row.get("coordinates") or {}
        flag = row.get("flag") or {}
        postal_code = row.get("postal_code") or {}

        country = {
            # Names
            "common_name": names.get("common"),
            "official_name": names.get("official"),
            "native_names": names.get("native") or {},
            "translations": names.get("translations") or {},
            "alternates": names.get("alternates") or [],

            # Codes
            "alpha_2": codes.get("alpha_2"),
            "alpha_3": codes.get("alpha_3"),
            "ccn3": codes.get("ccn3"),
            "cioc": codes.get("cioc"),
            "fifa": codes.get("fifa"),
            "fips": codes.get("fips"),
            "gec": codes.get("gec"),

            # Capitals
            "capitals": row.get("capitals") or [],

            # Flag
            "flag": flag,

            # Geography
            "region": row.get("region"),
            "subregion": row.get("subregion"),
            "area_km2": area.get("kilometers"),
            "area_miles2": area.get("miles"),
            "borders": row.get("borders") or [],
            "continents": row.get("continents") or [],
            "latitude": coordinates.get("lat"),
            "longitude": coordinates.get("lng"),

            # Currencies
            "currencies": row.get("currencies") or [],

            # Languages
            "languages": row.get("languages") or [],

            # Population
            "population": row.get("population"),

            # Other lists
            "timezones": row.get("timezones") or [],
            "tlds": row.get("tlds") or [],

            # Postal code
            "postal_code": postal_code,

            # Government
            "government_type": row.get("government_type"),
            "landlocked": row.get("landlocked"),

            # Memberships
            "memberships": row.get("memberships") or {}
        }

        countries_data.append(country)

    return pd.DataFrame(countries_data)
