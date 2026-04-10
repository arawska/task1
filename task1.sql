DO $$
DECLARE
    eur_to_usd CONSTANT NUMERIC := 1.2;
BEGIN
    DROP TABLE IF EXISTS summary;

    CREATE TABLE summary AS
    SELECT
        year AS publication_year,
        COUNT(*) AS book_count,
        ROUND(
            AVG(
                CASE
                    WHEN price_raw LIKE '$%'
                        THEN CAST(REPLACE(price_raw, '$', '') AS NUMERIC)
                    WHEN price_raw LIKE '€%'
                        THEN CAST(REPLACE(price_raw, '€', '') AS NUMERIC) * eur_to_usd
                END
            ),
            2
        ) AS average_price_usd
    FROM books
    GROUP BY year
    ORDER BY year;
END $$;

SELECT * FROM summary;
