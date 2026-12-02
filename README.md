# End-to-End Sales Analytics Platform

## 1. Gambaran Umum Proyek

Proyek ini bertujuan membangun sebuah platform analitik penjualan secara end-to-end menggunakan dataset Online Retail.

Pipeline dirancang untuk mengolah data transaksi mentah melalui proses Data Ingestion, Data Validation, Data Cleaning, dan Data Transformation. Data yang telah diproses disimpan di Google BigQuery dan digunakan sebagai sumber data untuk dashboard Business Intelligence menggunakan Looker Studio.

Seluruh workflow pengolahan data diatur dan dijalankan menggunakan Apache Airflow.

## 2. Tujuan Proyek

- Membangun pipeline Data Ingestion untuk mengambil data transaksi.
- Melakukan Data Validation, Data Cleaning, dan Data Transformation.
- Menerapkan arsitektur Bronze, Silver, dan Gold.
- Mengatur dan mengotomatisasi workflow menggunakan Apache Airflow.
- Menyimpan data hasil pengolahan ke Google BigQuery.
- Membuat dashboard analitik penjualan menggunakan Looker Studio.

## 3. Dataset

**Nama Dataset:** Online Retail Dataset  
**Sumber:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online-retail)

Dataset berisi 541.909 baris transaksi dengan 8 kolom utama. Data mencakup periode transaksi dari 1 Desember 2010 hingga 9 Desember 2011.

Dalam proyek ini digunakan file CSV mirror dari dataset UCI untuk mempermudah proses pengambilan data.

## 4. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Menjalankan proses Data Ingestion dan pipeline |
| Pandas | Membaca dan mengolah data CSV |
| SQL | Data Validation dan Data Transformation |
| Apache Airflow | Workflow Orchestration |
| Docker | Menjalankan lingkungan Apache Airflow |
| Google BigQuery | Data Warehouse dan penyimpanan data |
| Looker Studio | Visualisasi dan Business Intelligence Dashboard |

## 5. Arsitektur Data

Proyek ini menggunakan pendekatan Medallion Architecture yang terdiri dari tiga lapisan:

- **Bronze Layer:** Menyimpan data transaksi mentah hasil ingestion.
- **Silver Layer:** Menyimpan data yang telah dibersihkan dan ditransformasikan.
- **Gold Layer:** Menyimpan data hasil agregasi yang siap digunakan untuk analisis bisnis.

### Alur Pipeline

Online Retail CSV → Extract → Bronze → Validate → Transform → Silver → Gold → Looker Studio

## 6. Proses Data Cleaning dan Transformation

Proses pembersihan dan transformasi data meliputi:

- Menghapus data duplikat berdasarkan keseluruhan kolom.
- Mengecualikan transaksi pembatalan yang memiliki InvoiceNo diawali huruf `C`.
- Mengecualikan transaksi dengan Quantity kurang dari atau sama dengan nol.
- Mengecualikan transaksi dengan UnitPrice kurang dari atau sama dengan nol.
- Mengubah InvoiceDate menjadi tipe data DATETIME.
- Mengubah CustomerID menjadi tipe data integer yang dapat menyimpan NULL.
- Mempertahankan data dengan CustomerID yang kosong.
- Membuat kolom Revenue dengan rumus Quantity × UnitPrice.

## 7. Struktur Data BigQuery

Data disimpan dalam tiga dataset BigQuery:

**Bronze**
- `online_retail`

**Silver**
- `online_retail_clean`

**Gold**
- `sales_kpi`
- `revenue_trend`
- `sales_by_country`
- `top_products`

## 8. Implementasi Apache Airflow

Apache Airflow digunakan untuk mengatur dan menjalankan workflow melalui DAG bernama `sales_analytics_pipeline`.

DAG terdiri dari empat task:

1. **extract_data:** Membaca dataset CSV sebagai sumber data.
2. **load_to_bronze:** Memasukkan data mentah ke tabel Bronze di BigQuery.
3. **validate_data:** Melakukan pemeriksaan kualitas dan validitas data.
4. **transform_data:** Menjalankan SQL untuk menghasilkan tabel Silver dan Gold.

Pipeline menerapkan dependency antar-task, konfigurasi retry, serta mekanisme pemicu manual melalui Airflow UI.

## 9. Business Intelligence Dashboard

Dashboard dibuat menggunakan Looker Studio dengan sumber data dari tabel Gold di BigQuery.

### Key Performance Indicators (KPI)

- Total Revenue
- Total Orders
- Average Order Value (AOV)
- Total Customers

### Visualisasi

- Daily Revenue Trend
- Sales Performance by Country
- Top 5 Products by Revenue

### Filter Interaktif

- Date Range Filter
- Country Filter

**Link Dashboard:**  
[https://datastudio.google.com/reporting/c89758f7-65c1-44e5-8bc3-787a017d5922/page/bijEG]

## 10. Cara Menjalankan Proyek

### Persyaratan

- Docker Desktop
- Docker Compose
- Google Cloud Project
- Dataset BigQuery: `bronze`, `silver`, dan `gold`
- Google Cloud Service Account dengan hak akses BigQuery yang sesuai

### Persiapan

1. Clone repository proyek.
2. Konfigurasikan environment variable melalui file `.env`.
3. Download dataset(link ada dibagian penjelasan dataset) dan letakkan di `data/raw`
4. Tempatkan file JSON Service Account Google Cloud di `secrets/gcp-key.json`.
5. Bangun dan jalankan lingkungan Apache Airflow:

```bash
docker compose up -d --build
```

5. Buka Airflow UI melalui browser:

```text
http://localhost:8080
```

6. Aktifkan dan jalankan DAG `sales_analytics_pipeline` melalui Airflow UI.

### Keamanan Credential

Jangan mengunggah file Service Account, API Key, password, atau credential lainnya ke repository GitHub.

## 11. Hasil Proyek

Pipeline berhasil memproses 541.909 baris data mentah dan menghasilkan:

- 524.878 baris data pada Silver Layer.
- 1 tabel ringkasan KPI.
- 305 baris data tren pendapatan harian.
- 38 baris data penjualan berdasarkan negara.
- 5 baris data produk dengan revenue tertinggi.

Tabel pada Gold Layer digunakan sebagai sumber data untuk dashboard Looker Studio.

## 12. Pengembangan Selanjutnya

Beberapa pengembangan yang dapat dilakukan:

- Meningkatkan kemampuan filter dashboard agar seluruh visualisasi dapat merespons filter tanggal dan negara.
- Menambahkan monitoring dan notifikasi ketika pipeline mengalami kegagalan.
- Menerapkan penanganan terpisah untuk transaksi pembatalan dan retur.
- Mengoptimalkan query BigQuery dan proses pengolahan data.

---