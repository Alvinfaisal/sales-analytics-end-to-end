from pathlib import Path
import pandas as pd


def extract_data():
    # lokasi file dataset didalam container airflow (volume mounting)
    raw_file = Path("/opt/airflow/data/raw/online_retail.csv")

    # pastikan file sumber tersedia
    if not raw_file.exists():
        raise FileNotFoundError(f"Dataset tidak ditemukan: {raw_file}")

    print("Memulai proses ekstraksi")

    # Baca dataset
    df = pd.read_csv(raw_file, encoding="latin1")

    # Informasi hasil extraction
    print("Extraction Berhasil")
    print(f"Jumlah baris: {len(df)}")
    print(f"Jumlah kolom: {len(df.columns)}")
    print(f"Nama kolom: {list(df.columns)}")

    return str(raw_file)


if __name__ == "__main__":
    extract_data()
