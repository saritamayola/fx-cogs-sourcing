# FX-COGS-Sourcing

Aplikasi CLI Python untuk membandingkan kurs bank dan mencari supplier dengan HPP per unit termurah.

## Menjalankan di Visual Studio Code
Butuh Python 3.8 atau lebih baru, tanpa pustaka tambahan.

1. Ekstrak ZIP, lalu buka **File > Open Folder** dan pilih folder proyek ini.
2. Buka **Terminal > New Terminal**.
3. Jalankan:

       python 02_Source_Code/main.py
       python 04_Pengujian/uji_program.py

Jika `python` tidak dikenali di Windows, gunakan `py`.
Tulis angka tanpa pemisah ribuan, dengan titik untuk desimal: `1500000` atau `12.5`.

## Menu
1. Kurs Bank & Tren: kurs terbaru, selisih, tanggal data, dan riwayat.
2. Cek HPP: bandingkan supplier dan bank untuk satu barang, urut dari termurah.
3. Total Proyek: hitung modal beberapa barang.
4. Tambah Supplier: simpan supplier baru ke `produk_bom.csv`.
5. Cari Supplier: cari berdasarkan barang, toko, atau negara.
6. Keluar.

## Struktur kode (`02_Source_Code`)
- `main.py`: menu dan validasi input
- `algorithms.py`: HPP, kombinasi termurah, selection sort, dan sequential search
- `analytics.py`: tampilan tabel
- `file_handler.py`: baca dan tulis CSV
- `data/kurs_harian.csv`: tanggal, sumber_bank, mata_uang, kurs_idr (JPY per 1 yen)
- `data/produk_bom.csv`: barang, supplier, harga, ongkir, dan minimal order

Tambahkan kurs baru di bagian bawah `kurs_harian.csv` dengan urutan tanggal naik.

## Catatan
- BI hanya kurs acuan dan tidak ikut dipilih sebagai bank termurah.
- CNH dan CNY dianggap setara.
- Jika pesanan di bawah minimal order, jumlah dinaikkan ke minimal order.

- CNH dan CNY dianggap setara.
- Jika pesanan di bawah minimal order, jumlah dinaikkan ke minimal order.
