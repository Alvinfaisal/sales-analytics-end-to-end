from pathlib import Path

import pandas as pd
from google.cloud import bigquery

# konfigurasi bigquery
PROJECT_ID = "unified-chess-497512-r9"
DATASET_ID = "bronze"
TABLE_ID = "online_retail"

# Lokasi dataset
RAW_FILE = Path("/opt/airflow/data/raw/online_retail.csv")


def load_to_bronze():
    print("Memulai proses loading ke bronze")

    # 1. Baca CSV menggunakan Pandas
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {RAW_FILE}")

    df = pd.read_csv(RAW_FILE, encoding="latin1")

    print(f"Data berhasil dibaca: {len(df)} baris")

    # 2. Membuat koneksi ke bigquery
    client = bigquery.Client(project=PROJECT_ID)

    # 3. Tentukan tabel tujuan
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

    # 4. Konfigurasi proses upload
    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_TRUNCATE",
        autodetect=True,
        source_format=bigquery.SourceFormat.CSV,
    )

    # 5. Upload dataframe ke bigquery
    job = client.load_table_from_dataframe(df, table_ref, job_config=job_config)

    job.result()

    # 6. Verifikasi hasil upload
    table = client.get_table(table_ref)

    print("Loading berhasil!")
    print(f"Nama tabel: {table.full_table_id}")
    print(f"Jumlah baris: {table.num_rows}")
    print(f"Jumlah kolom: {len(table.schema)}")


if __name__ == "__main__":
    load_to_bronze()
