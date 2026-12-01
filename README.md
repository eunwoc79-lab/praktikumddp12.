# Kantin Insight — Dashboard Penjualan

Aplikasi dashboard interaktif untuk menganalisis transaksi penjualan kantin menggunakan Python, Streamlit, dan CSV.

## Fitur
- Dataset CSV berisi 48 baris transaksi.
- Filter rentang tanggal, kategori, dan produk di sidebar.
- Tiga metric: pendapatan, jumlah transaksi, dan produk terjual.
- Grafik tren pendapatan harian, penjualan per kategori, dan produk terlaris.
- Tabel transaksi dan tombol unduh hasil filter.

## Menjalankan di laptop

### 1. Ekstrak ZIP
Ekstrak folder `dashboard_penjualan_kantin` ke lokasi yang mudah ditemukan.

### 2. Buka folder di VS Code
Pilih **File → Open Folder**, lalu pilih folder `dashboard_penjualan_kantin`.

### 3. Buka terminal VS Code
Pilih **Terminal → New Terminal**.

### 4. Buat virtual environment (disarankan)
Windows:
```bash
py -m venv .venv
.venv\Scripts\activate
```

Jika perintah `py` tidak tersedia, coba:
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 5. Install library
```bash
python -m pip install -r requirements.txt
```

### 6. Jalankan dashboard
```bash
python -m streamlit run app.py
```
Browser biasanya terbuka otomatis di `http://localhost:8501`. Jika tidak, salin alamat tersebut ke browser.

Untuk menghentikan aplikasi, klik terminal lalu tekan `Ctrl + C`.

## Deploy gratis ke Streamlit Community Cloud

1. Buat akun GitHub dan login.
2. Buat repository baru, misalnya `dashboard-penjualan-kantin`.
3. Upload seluruh isi folder project (app.py, requirements.txt, dan folder data).
4. Buka https://share.streamlit.io/ lalu login dengan GitHub.
5. Pilih **Create app**.
6. Pilih repository, branch `main`, dan file utama `app.py`.
7. Klik **Deploy**. Tunggu proses selesai.
8. Salin URL aplikasi publik yang diberikan Streamlit.

Pastikan `app.py`, `requirements.txt`, dan folder `data` berada di root repository seperti struktur berikut:

```text
dashboard_penjualan_kantin/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── data_penjualan.csv
```

## Catatan
Dataset ini adalah data simulasi untuk tugas pembelajaran, bukan data transaksi kantin sungguhan.
