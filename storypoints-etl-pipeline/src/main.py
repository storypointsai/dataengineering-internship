import logging
import os

from extract import extract_clickstream, extract_transactions, extract_currency_rates
from transform import standardize_columns, convert_timestamp, deduplicate, enrich_transactions
from load import save_processed, upload_to_gcs

from dotenv import load_dotenv

load_dotenv()

BUCKET_NAME = os.getenv("BUCKET_NAME")

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def process_clickstream():

    for chunk in extract_clickstream("data/raw/clickstream.csv"):

        chunk = standardize_columns(chunk)

        chunk = deduplicate(chunk)

        file_path, gcs_path = save_processed(chunk, "clickstream")

        upload_to_gcs(file_path, BUCKET_NAME, gcs_path)

        logging.info(f"Processed clickstream chunk with {len(chunk)} records")


def process_transactions():

    rates = extract_currency_rates()

    for chunk in extract_transactions("data/raw/transactions.csv"):

        chunk = standardize_columns(chunk)

        chunk = deduplicate(chunk)

        chunk = enrich_transactions(chunk, rates)

        file_path, gcs_path = save_processed(chunk, "transactions")

        upload_to_gcs(file_path, BUCKET_NAME, gcs_path)

        logging.info(f"Processed transactions chunk with {len(chunk)} records")


if __name__ == "__main__":

    process_clickstream()

    process_transactions()

    print("Pipeline completed successfully.")
