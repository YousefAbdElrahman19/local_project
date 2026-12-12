
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


# 1. Database connection function
def get_connection(dbname=None):
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=dbname or os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD")
    )


# 2. Create database if it doesn't exist
def create_db():
    db_name = os.getenv("POSTGRES_DB")

    conn = get_connection(dbname="postgres")
    conn.autocommit = True

    try:
        with conn.cursor() as cur:

            cur.execute(
                "SELECT 1 FROM pg_database WHERE datname = %s",
                (db_name,)
            )

            if cur.fetchone() is None:
                cur.execute(
                    f'CREATE DATABASE "{db_name}"'
                )
                print(f"Database '{db_name}' created successfully!")

            else:
                print(f"Database '{db_name}' already exists.")

    except Exception as e:
        print(f"Database creation error: {e}")
        raise

    finally:
        conn.close()


# 3. Execute SQL files
def execute_sql_file(conn, file_path):
    try:
        with conn.cursor() as cur:

            with open(file_path, "r") as file:
                sql_script = file.read()

            cur.execute(sql_script)

        conn.commit()
        print(f"Executed successfully: {file_path}")

    except Exception as e:
        conn.rollback()
        print(f"Error executing {file_path}: {e}")
        raise



def all_files(conn):
    sql_files = [
        "sql/create_tables.sql"
    ]

    try:
        for file_path in sql_files:
            execute_sql_file(conn, file_path)

        print("All SQL files executed successfully!")

    finally:
        conn.close()
        print("Connection closed.")

def load(conn, data):
    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO staging.countries
                (name, code, capital, population, currency, languages)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, data)

        conn.commit()
        print(f"Inserted: {data[0]}")

    except Exception as e:
        conn.rollback()
        print(f"Error executing insert: {e}")
        raise

# 5. Main execution
if __name__ == "__main__":

    try:
        # Create database
        create_db()

        # Connect to the new database
        conn = get_connection()

        # Execute SQL files
        all_files(conn)

    except Exception as e:
        print(f"Pipeline initialization failed: {e}")
