import pandas as pd
import requests
import os
from dotenv import load_dotenv
from datetime import datetime
import json

load_dotenv()

API_KEY = os.getenv("EXCHANGE_API_KEY")


def extract_clickstream(file_path, chunksize=50000):
    """Extract clickstream in chunks"""
    for chunk in pd.read_csv(file_path, chunksize=chunksize):
        yield chunk


def extract_transactions(file_path, chunksize=50000):
    """Extract transactions in chunks"""
    for chunk in pd.read_csv(file_path, chunksize=chunksize):
        yield chunk


def extract_currency_rates():
    """Extract currency rates from API"""

    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("API request failed")

    data = response.json()

    # Save raw JSON
    today = datetime.utcnow().strftime("%Y-%m-%d")

    os.makedirs(f"data/raw/api_currency/{today}", exist_ok=True)

    with open(f"data/raw/api_currency/{today}/rates.json", "w") as f:
        json.dump(data, f)

    return data["conversion_rates"]
