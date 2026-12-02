from pathlib import Path
from google.cloud import bigquery

PROJECT_ID = "unified-chess-497512-r9"
TABLE_ID = f"{PROJECT_ID}.bronze.online_retail"


def validate_data():

    # membuat koneksi ke bigquery
    client = bigquery.Client(project=PROJECT_ID)

    sql_path = Path("/opt/airflow/sql/validation/validate_bronze.sql")

    query_template = sql_path.read_text(encoding="utf-8")

    query = query_template.format(table_id=TABLE_ID)

    result = client.query(query).result()

    # Mengambil satu baris hasil agregasi
    report = dict(next(iter(result)))

    return report


if __name__ == "__main__":
    report = validate_data()

    print("\n========== VALIDATION REPORT ==========")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nValidasi selesai!")
