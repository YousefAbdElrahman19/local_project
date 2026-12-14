
import uuid

from dotenv import load_dotenv
import os

from api_extract import extract_countries
# from transform import transform_countries
from postgress_connection import  get_connection, load_bronze
load_dotenv()

raw_data = extract_countries(
    os.getenv("COUNTRY_API_URL"),
    os.getenv("COUNTRY_API_KEY")
)
run_id = str(uuid.uuid4())
load_bronze(get_connection(), raw_data, run_id)
# read from bronze 
# clean and tr 
# save to silver 
# read from silver 
# gold and moldling 
# save to gold


# tr = transform_countries(raw_data)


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
