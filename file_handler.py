import csv

def baca_kurs_per_bank(nama_file="data/kurs_harian.csv"):
    """Membaca kurs terbaru untuk setiap bank ke dalam dictionary bersarang."""
    kurs_bank = {}
    try:
        with open(nama_file, mode="r", encoding="utf-8") as file:
            pembaca = csv.DictReader(file)
            for baris in pembaca:
                bank = baris["sumber_bank"]
                kode = baris["mata_uang"]
                nilai = float(baris["kurs_idr"])
                if bank not in kurs_bank:
                    kurs_bank[bank] = {"IDR": 1.0}
                kurs_bank[bank][kode] = nilai
    except FileNotFoundError:
        print(f"[Error] File '{nama_file}' tidak ditemukan!")
    except ValueError:
        print(f"[Error] Format angka di '{nama_file}' tidak valid!")
    return kurs_bank

def baca_riwayat_kurs(nama_file="data/kurs_harian.csv"):
    """Membaca seluruh riwayat kurs per tanggal dan per bank."""
    riwayat = []
    try:
        with open(nama_file, mode="r", encoding="utf-8") as file:
            pembaca = csv.DictReader(file)
            for baris in pembaca:
                if baris["mata_uang"] != "IDR":
                    riwayat.append({
                        "tanggal": baris["tanggal"],
                        "sumber_bank": baris["sumber_bank"],
                        "mata_uang": baris["mata_uang"],
                        "kurs_idr": float(baris["kurs_idr"])
                    })
    except FileNotFoundError:
        print(f"[Error] File '{nama_file}' tidak ditemukan!")
    except ValueError:
        print(f"[Error] Format angka di '{nama_file}' tidak valid!")
    return riwayat

def baca_supplier(nama_file="data/produk_bom.csv"):
    """Membaca daftar bahan dan supplier dari file CSV dengan error handling."""
    daftar_supplier = []
    try:
        with open(nama_file, mode="r", encoding="utf-8") as file:
            pembaca = csv.DictReader(file)
            for baris in pembaca:
                item = {
                    "nama_bahan": baris["nama_bahan"],
                    "toko_supplier": baris["toko_supplier"],
                    "negara": baris["negara"],
                    "mata_uang": baris["mata_uang"],
                    "harga_satuan": float(baris["harga_satuan"]),
                    "ongkir": float(baris["ongkir"]),
                    "min_order": int(baris["min_order"])
                }
                daftar_supplier.append(item)
    except FileNotFoundError:
        print(f"[Error] File '{nama_file}' tidak ditemukan!")
    except ValueError:
        print(f"[Error] Format data angka di '{nama_file}' rusak!")
    return daftar_supplier

def tambah_supplier_csv(item_baru, nama_file="data/produk_bom.csv"):
    """Menambahkan data supplier baru ke file CSV."""
    kolom = ["nama_bahan", "toko_supplier", "negara", "mata_uang", "harga_satuan", "ongkir", "min_order"]
    try:
        with open(nama_file, mode="a", newline="", encoding="utf-8") as file:
            penulis = csv.DictWriter(file, fieldnames=kolom)
            penulis.writerow(item_baru)
    except Exception as e:
        print(f"[Error] Gagal menyimpan data: {e}")
