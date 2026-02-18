from google.cloud import storage
from datetime import datetime
import os


def upload_to_gcs(local_file, bucket_name, destination_path):

    client = storage.Client()

    bucket = client.bucket(bucket_name)

    blob = bucket.blob(destination_path)

    blob.upload_from_filename(local_file)

    print(f"Uploaded {local_file} → gs://{bucket_name}/{destination_path}")


def save_processed(df, dataset_name):

    today = datetime.utcnow().strftime("%Y-%m-%d")

    folder = f"data/processed/{dataset_name}/ingest_date={today}"

    os.makedirs(folder, exist_ok=True)

    file_path = f"{folder}/data.csv"

    df.to_csv(file_path, index=False)

    return file_path, f"{dataset_name}/ingest_date={today}/data.csv"
