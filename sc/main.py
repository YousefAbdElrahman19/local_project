
from dotenv import load_dotenv
import os

from api_extract import extract_countries
from transform import transform_countries
from postgress_connection import load, get_connection

load_dotenv()

raw_data = extract_countries(
    os.getenv("COUNTRY_API_URL"),
    os.getenv("COUNTRY_API_KEY")
)

tr = transform_countries(raw_data)
tr.to_csv("transformed_countries.csv", index=False)
# conn = get_connection()

# try:
#     for row in tr.itertuples(index=False, name=None):
#         row = tuple(
#             value.item() if hasattr(value, "item") else value
#             for value in row
#         )

#         load(conn, row)
# finally:
#     conn.close()
#     print("Database connection closed.")
