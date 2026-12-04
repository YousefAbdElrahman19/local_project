
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Database connection
conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)

print("Connected successfully!")

try:
    with conn.cursor() as cur:

        # Run SQL files in order
        sql_files = [
            "sql/create_tables.sql"
         
        ]

        for file_path in sql_files:
            with open(file_path, "r") as file:
                sql = file.read()

            cur.execute(sql)
            print(f"Executed: {file_path}")

    conn.commit()
    print("All SQL files executed successfully!")

except Exception as e:
    conn.rollback()
    print(f"Error: {e}")

finally:
    conn.close()
    print("Connection closed.")
