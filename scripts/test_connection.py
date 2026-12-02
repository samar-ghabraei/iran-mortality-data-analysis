import os
import psycopg


def test_connection():
    try:
        with psycopg.connect(
            host=os.getenv("POSTGRES_HOST"),
            port=os.getenv("POSTGRES_PORT"),
            dbname=os.getenv("POSTGRES_DB"),
            user=os.getenv("POSTGRES_USER"),
            password=os.getenv("POSTGRES_PASSWORD")
        ) as conn:

            with conn.cursor() as cur:
                cur.execute(
                    "SELECT current_database(), version();"
                )

                result = cur.fetchone()

                print("Connection successful!")
                print("Database:", result[0])
                print("PostgreSQL:", result[1])

    except psycopg.Error as error:
        print("Database connection failed:", error)


if __name__ == "__main__":
    test_connection()