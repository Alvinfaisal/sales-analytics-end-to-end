from pathlib import Path
from google.cloud import bigquery

PROJECT_ID = "unified-chess-497512-r9"

SQL_FILE = Path("/opt/airflow/sql/transform_sales.sql")


def transform_data():

    print("Memulai proses transformation...")

    # 1. Memastikan file SQL tersedia
    if not SQL_FILE.exists():
        raise FileNotFoundError(f"File SQL tidak ditemukan: {SQL_FILE}")

    # 2. Membaca isi file SQL
    query = SQL_FILE.read_text(encoding="utf-8")

    print("SQL berhasil dibaca.")

    # 3. Membuat koneksi BigQuery
    client = bigquery.Client(project=PROJECT_ID)

    # 4. Menjalankan seluruh query SQL
    job = client.query(query)

    # 5. Menunggu sampai proses selesai
    job.result()

    print("Transformation berhasil!")
    print(f"BigQuery Job ID: {job.job_id}")

    # 6. Memeriksa hasil tabel Silver
    silver_table = client.get_table(f"{PROJECT_ID}.silver.online_retail_clean")

    print(f"Jumlah baris Silver: {silver_table.num_rows}")

    # 7. Memeriksa tabel Gold
    gold_tables = ["sales_kpi", "revenue_trend", "sales_by_country", "top_products"]

    for table_name in gold_tables:

        table = client.get_table(f"{PROJECT_ID}.gold.{table_name}")

        print(f"Tabel {table_name}: {table.num_rows} baris")

    print("Seluruh proses transformation selesai!")


if __name__ == "__main__":
    transform_data()
