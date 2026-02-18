# StoryPoints AI — ETL Pipeline

ETL pipeline to extract, transform, and load clickstream, transaction, and currency data into Google Cloud Storage (GCS).

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Datasets](#datasets)
3. [Project Structure](#project-structure)
4. [ETL Pipeline](#etl-pipeline)
5. [Setup Instructions](#setup-instructions)
6. [Execution](#execution)
7. [Assumptions](#assumptions)
8. [Architecture Diagram](#architecture-diagram)
9. [Results & Observations](#results--observations)
10. [Next Steps](#next-steps)

---

## Project Overview

This project simulates a real-world ETL pipeline for StoryPoints AI. It:
- Extracts data from CSV files and a live currency conversion API.
- Transforms data by cleaning, standardizing, deduplicating, and enriching transactions with USD amounts.
- Loads processed datasets into a structured, partitioned Google Cloud Storage (GCS) bucket.


## Datasets

| Dataset | Format | Approx. rows | Description |
|---------|--------|--------------:|-------------|
| clickstream.csv | CSV | ~200k | Website clickstream events |
| transactions.csv | CSV | ~100k | Customer purchase transactions |
| ExchangeRate-API | JSON (API) | Live | USD-based currency conversion rates |


## Project Structure

```
storypoints-etl-pipeline
├── data/
│   ├── raw/                 # Original CSVs and raw API JSON
│   └── processed/           # Cleaned, partitioned CSVs ready for GCS
├── logs/                    # ETL execution logs
├── src/
│   ├── extract.py           # Extract CSVs and API data
│   ├── transform.py         # Data cleaning and enrichment
│   ├── load.py              # Save processed data and upload to GCS
│   └── main.py              # Orchestrates full pipeline
├── config/                  # Configuration files
├── .env                     # API keys and bucket info (not committed)
├── README.md
└── requirements.txt
```


## ETL Pipeline

1. Extract
   - Reads `clickstream.csv` and `transactions.csv` in configurable chunks (default: 50,000 rows).
   - Fetches live currency conversion rates (ExchangeRate-API).
   - Saves raw API responses under `data/raw/api_currency/YYYY-MM-DD/`.

2. Transform
   - Standardizes column names (lowercase, trimmed).
   - Converts timestamps to UTC.
   - Removes duplicates.
   - Enriches transactions with `amount_in_usd` using fetched rates.

3. Load
   - Saves processed CSVs in `data/processed/<dataset>/ingest_date=YYYY-MM-DD/`.
   - Uploads processed files to a configured GCS bucket while preserving the partitioned layout.

4. Logging
   - Logs record counts, API failures, and warnings for missing inputs to `logs/pipeline.log`.


## Setup Instructions

1. Clone repository

```bash
git clone <your-repo-link>
cd storypoints-etl-project
```

2. Create and activate a Python virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Configure environment variables

Create a `.env` file in the project root and add:

```
EXCHANGE_API_KEY=your_api_key_here
BUCKET_NAME=your_bucket_name_here
```

Optional configuration (example): adjust chunk sizes or local paths in `config/` if present.


## Execution

Run the full ETL pipeline from the project root:

```bash
python src/main.py
```

What happens during execution:
- Clickstream and transactions are processed in chunks (default 50k rows per chunk).
- Exchange rates are fetched live and saved to `data/raw/api_currency/YYYY-MM-DD/`.
- Processed files are saved to `data/processed/<dataset>/ingest_date=YYYY-MM-DD/` and uploaded to the configured GCS bucket.
- Logs written to `logs/pipeline.log` capture record counts and any API or processing errors.


## Assumptions

- CSV timestamps are in a local timezone and are converted to UTC during transform.
- The currency API is mostly reliable; code includes basic retry logic for transient failures.
- CSV files are reasonably sized for chunked processing (50k rows per chunk by default).
- Data may contain duplicates; deduplication occurs in the transform step.


## Architecture Diagram

High-level flow:

```
clickstream.csv, transactions.csv, ExchangeRate API
           |
           v
     Extract layer (chunked reads, API fetch)
           |
           v
    Transform layer (clean, dedupe, UTC, enrich)
           |
           v
      Load layer (save partitions, upload to GCS)
           |
           v
      Google Cloud Storage (partitioned folders)
```



## Results & Observations

- Processed ~200k clickstream rows in 4 chunks (example run).
- Processed ~100k transaction rows in 2 chunks (example run).
- Transactions enriched with `amount_in_usd` using live API rates.
- Processed datasets uploaded to GCS under partitioned paths.
- Logs capture API responses, failures, and record counts.


