from file_handler import baca_kurs_per_bank, baca_riwayat_kurs, baca_supplier, tambah_supplier_csv
from algorithms import cari_kombinasi_terbaik
from analytics import tampilkan_kurs_dan_tren, tampilkan_hasil_hpp, tampilkan_rekap_proyek

CYAN, HIJAU, KUNING, MERAH, TEBAL, RESET = "\033[96m", "\033[92m", "\033[93m", "\033[91m", "\033[1m", "\033[0m"

def input_valid(pesan, mode="float", boleh_nol=False):
    while True:
        teks = input(pesan).strip()
        if mode == "teks":
            if teks: return teks
            print(f"{MERAH}[Error] Input tidak boleh kosong!{RESET}")
            continue
        try:
            val = int(teks) if mode == "int" else float(teks)
            if val > 0 or (boleh_nol and val == 0): return val
            print(f"{MERAH}[Error] Angka tidak valid.{RESET}")
        except ValueError:
            print(f"{MERAH}[Error] '{teks}' bukan angka!{RESET}")

def pilih_barang(daftar):
    unik = list(dict.fromkeys(x["nama_bahan"] for x in daftar))
    if not unik:
        print(f"{KUNING}[!] Data supplier kosong.{RESET}")
        return None
    for i, nama in enumerate(unik, 1): print(f"  {CYAN}{i}{RESET}. {nama}")
    idx = input_valid(f"Pilih nomor barang (1-{len(unik)}): ", "int")
    return unik[idx - 1] if 1 <= idx <= len(unik) else print(f"{MERAH}[Error] Nomor di luar daftar!{RESET}")

def main():
    kurs_bank, riwayat, supplier = baca_kurs_per_bank(), baca_riwayat_kurs(), baca_supplier()
    while True:
        print(f"\n{CYAN}{TEBAL}=== FX-COGS SOURCING ==={RESET}\n1. Kurs Bank & Tren  2. Cek HPP (1 Barang)  3. Total Proyek  4. Tambah Supplier  5. Keluar")
        pilih = input("Pilih menu (1-5): ").strip()

        if pilih == "1":
            tampilkan_kurs_dan_tren(kurs_bank, riwayat) if kurs_bank else print(f"{KUNING}[!] Data kurs kosong.{RESET}")
        elif pilih == "2" and (barang := pilih_barang(supplier)):
            qty = input_valid("Jumlah unit: ", "int")
            pajak = input_valid("Pajak impor % (0 jika bebas): ", "float", True)
            ringkasan, pemenang = cari_kombinasi_terbaik(barang, qty, supplier, kurs_bank, pajak)
            tampilkan_hasil_hpp(barang, qty, pajak, ringkasan, pemenang)
        elif pilih == "3":
            keranjang, pajak = [], input_valid("Pajak impor % semua item (0 jika bebas): ", "float", True)
            while True:
                if barang := pilih_barang(supplier):
                    qty = input_valid("Jumlah unit: ", "int")
                    _, pemenang = cari_kombinasi_terbaik(barang, qty, supplier, kurs_bank, pajak)
                    if pemenang:
                        keranjang.append(pemenang)
                        print(f"{HIJAU}[✓] {barang} ({qty} unit) masuk daftar.{RESET}")
                if input("Tambah barang lain? (y/n): ").strip().lower() != "y": break
            if keranjang: tampilkan_rekap_proyek(keranjang)
        elif pilih == "4":
            valas_list = ["IDR", "USD", "CNH", "JPY"]
            nama, toko, negara = input_valid("Nama bahan: ", "teks"), input_valid("Toko: ", "teks"), input_valid("Negara: ", "teks")
            print("Valas: 1.IDR  2.USD  3.CNH  4.JPY")
            v = input_valid("Pilih valas (1-4): ", "int")
            if 1 <= v <= 4:
                valas = valas_list[v - 1]
                tambah_supplier_csv({"nama_bahan": nama, "toko_supplier": toko, "negara": negara, "mata_uang": valas,
                                     "harga_satuan": input_valid(f"Harga ({valas}): "), "ongkir": input_valid(f"Ongkir ({valas}): ", boleh_nol=True),
                                     "min_order": input_valid("Min order: ", "int")})
                supplier = baca_supplier()
                print(f"{HIJAU}[✓] Supplier tersimpan!{RESET}")
        elif pilih == "5":
            break
        elif pilih not in ("2", "3", "4"):
            print(f"{KUNING}[!] Pilih angka 1 sampai 5.{RESET}")

if __name__ == "__main__":
    try: main()
    except KeyboardInterrupt: print(f"\n{KUNING}[!] Program dihentikan.{RESET}")
