import json
import re
import psycopg2
from psycopg2.extras import execute_values

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "postgres",
    "user": "admin",
    "password": "admin",
}
FILE_NAME = "task1_d.json"


def parse_file(text):
    text = re.sub(r':(\w+)=>', r'"\1":', text)
    return json.loads(text)


def main():
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        text = f.read()

    records = parse_file(text)
    print(f"Parsed: {len(records)} records")

    with psycopg2.connect(**DB_CONFIG) as conn:
        with conn.cursor() as cur:
            cur.execute("DROP TABLE IF EXISTS summary")
            cur.execute("DROP TABLE IF EXISTS books")
            cur.execute("""
                        CREATE TABLE books
                        (
                            id        TEXT,
                            title     TEXT,
                            author    TEXT,
                            genre     TEXT,
                            publisher TEXT,
                            year      INTEGER,
                            price_raw TEXT
                        )
                        """)

            insert_args = []
            for r in records:
                insert_args.append((
                    str(r.get("id")),
                    r.get("title"),
                    r.get("author"),
                    r.get("genre"),
                    r.get("publisher"),
                    r.get("year"),
                    r.get("price"),
                ))

            execute_values(
                cur,
                "INSERT INTO books (id, title, author, genre, publisher, year, price_raw) VALUES %s",
                insert_args,
            )

            cur.execute("SELECT COUNT(*) FROM books")
            inserted_count = cur.fetchone()[0]
            print(f"Inserted: {inserted_count} rows")

if __name__ == "__main__":
    main()
