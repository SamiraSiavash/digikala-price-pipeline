from datetime import datetime
import requests
import psycopg2
from pandas import json_normalize
import logging

# -------------------------------
#   PostgreSQL
# -------------------------------
WEB_URL = "https://api.digikala.com/v1/categories/mobile-phone/search/"
MAX_PAGE = 3
DATABASE = "Digikala"
CONNECTION_STRING = (
    f"dbname={DATABASE} "
    f"user=postgres "
    f"password=123456 "
    f"host=localhost "
    f"port=5432"
)
# -------------------------------
#   Logging
# -------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# -------------------------------
#   Functions
# -------------------------------
def fetch_products(url: str):
    """
    Fetch products from Digikala API and return a DataFrame.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    df = json_normalize(data["data"]["products"])[[
        "id", "title_fa", "title_en", "url.uri", "data_layer.brand",
        "data_layer.item_category2", "data_layer.item_category3",
        "rating.rate", "default_variant.price.selling_price",
        "default_variant.price.rrp_price"
    ]]

    df.columns = [
        "product_id", "title_fa", "title_en", "url", "brand",
        "category2", "category3", "rate", "selling_price", "rrp_price"
    ]
    return df


def get_total_pages(url: str):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    result = data["data"]["pager"]["total_pages"]
    return result


def create_table():
    try:
        with psycopg2.connect(CONNECTION_STRING) as con:
            cur = con.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS mobile_price_history (
                        id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                        product_id INT,
                        title_fa TEXT NOT NULL,
                        title_en TEXT NOT NULL,
                        url TEXT,
                        brand TEXT,
                        category2 TEXT,
                        category3 TEXT,
                        rate FLOAT,
                        selling_price FLOAT,
                        rrp_price FLOAT,
                        scraped_at TIMESTAMP
                    );
            """)

    except Exception:
        logger.exception("Error creating table")


def save_to_db(items, con):
    scraped_at = datetime.now()
    cur = con.cursor()
    for item in items.values:
        cur.execute("""
            INSERT INTO mobile_price_history(product_id,title_fa,title_en,url,brand,
            category2,category3,rate,selling_price,rrp_price,scraped_at) 
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                    (
                        item[0],
                        item[1],
                        item[2],
                        item[3],
                        item[4],
                        item[5],
                        item[6],
                        item[7],
                        item[8],
                        item[9],
                        scraped_at,
                    )
                    )


# -------------------------------
#   Main program
# -------------------------------
def run_etl():
    """
    Run the complete ETL pipeline:
    Extract -> Transform -> Load
    """
    create_table()

    with psycopg2.connect(CONNECTION_STRING) as con:
        con.autocommit = True

        pages = get_total_pages(WEB_URL)
        pages = min(pages, MAX_PAGE)

        for page in range(1, pages + 1):
            page_url = f"{WEB_URL}?page={page}"

            logger.info(f"Fetching page {page} of {pages}")

            items = fetch_products(page_url)
            save_to_db(items, con)

    logger.info(
        f"ETL completed successfully. Processed {pages} pages."
    )


if __name__ == "__main__":
    run_etl()
