HIJAU, CYAN, KUNING, MERAH, TEBAL, RESET = "\033[92m", "\033[96m", "\033[93m", "\033[91m", "\033[1m", "\033[0m"

def tampilkan_kurs_dan_tren(kurs_bank, riwayat_kurs):
    print(f"\n{CYAN}{TEBAL}1. KURS JUAL TERBARU & PERUBAHAN HARIAN (IDR){RESET}")
    print(f"{'Bank':<15} | {'USD (Selisih)':<20} | {'CNH (Selisih)':<19} | {'JPY (Selisih)':<17}\n" + "-" * 80)

    histori = {}
    for r in riwayat_kurs:
        histori.setdefault((r["sumber_bank"], r["mata_uang"]), []).append(r["kurs_idr"])

    def fmt(bank, valas, terbaru, lebar):
        d = histori.get((bank, valas), [])
        if len(d) < 2:
            return f"{f'{terbaru:,.2f} (Baru)':<{lebar}}"
        diff = d[-1] - d[-2]
        warna = HIJAU if diff < 0 else (MERAH if diff > 0 else "")
        tanda = f"({diff:+.2f})" if diff != 0 else "(0.00)"
        return f"{terbaru:,.2f} {warna}{tanda}{RESET}" + " " * max(0, lebar - len(f"{terbaru:,.2f} {tanda}"))

    for bank, r in kurs_bank.items():
        if bank != "Semua Bank":
            print(f"{bank:<15} | {fmt(bank,'USD',r.get('USD',0),20)} | {fmt(bank,'CNH',r.get('CNH',0),19)} | {fmt(bank,'JPY',r.get('JPY',0),17)}")

    if riwayat_kurs:
        print(f"\n{CYAN}{TEBAL}2. LOG RIWAYAT KURS HARIAN{RESET}\n{'Tanggal':<11} | {'Bank':<15} | {'Valas':<5} | {'Kurs (IDR)':>11}\n" + "-" * 50)
        for r in riwayat_kurs:
            print(f"{r['tanggal']:<11} | {r['sumber_bank']:<15} | {r['mata_uang']:<5} | {r['kurs_idr']:>11,.2f}")

def tampilkan_hasil_hpp(nama, qty, pajak, ringkasan, pemenang):
    if not ringkasan:
        return print(f"{KUNING}[!] Data '{nama}' tidak ditemukan.{RESET}")
    print(f"\n{CYAN}{TEBAL}ANALISIS HPP: {nama.upper()} ({qty} Unit | Pajak: {pajak}%){RESET}")
    print(f"{'Toko Supplier':<20} | {'Negara':<13} | {'Bank':<11} | {'Qty':>3} | {'HPP / Unit':>12}\n" + "-" * 71)
    for h in ringkasan:
        baris = f"{h['toko']:<20} | {h['negara']:<13} | {h['bank']:<11} | {h['qty']:>3} | Rp {h['hpp_unit']:>9,.0f}"
        print(f"{HIJAU}{TEBAL}{baris} ★{RESET}" if h == pemenang else baris)
    if pemenang:
        hemat = (max(x["hpp_unit"] for x in ringkasan) - pemenang["hpp_unit"]) * pemenang["qty"]
        print(f"\n{HIJAU}{TEBAL}★ TERBAIK: {pemenang['toko']} ({pemenang['negara']} - {pemenang['valas']}){RESET} via {pemenang['bank']} (Kurs Rp {pemenang['kurs']:,.2f})")
        print(f"  Rincian: Barang Rp {pemenang['biaya_barang']:,.0f} + Ongkir Rp {pemenang['ongkir']:,.0f} + Pajak Rp {pemenang['pajak']:,.0f}")
        print(f"  Total  : {TEBAL}Rp {pemenang['total_idr']:,.0f}{RESET} (Rp {pemenang['hpp_unit']:,.0f}/unit) | Hemat {HIJAU}Rp {hemat:,.0f}{RESET}")

def tampilkan_rekap_proyek(keranjang):
    print(f"\n{CYAN}{TEBAL}REKAP TOTAL MODAL PROYEK{RESET}\n{'Nama Barang':<24} | {'Toko Terbaik':<19} | {'Bank':<11} | {'Qty':>3} | {'Subtotal':>14}\n" + "-" * 82)
    for x in keranjang:
        print(f"{x['nama_bahan']:<24} | {x['toko']:<19} | {x['bank']:<11} | {x['qty']:>3} | Rp {x['total_idr']:>11,.0f}")
    print("-" * 82 + f"\n{TEBAL}TOTAL MODAL KESELURUHAN: {HIJAU}Rp {sum(x['total_idr'] for x in keranjang):,.0f}{RESET}")
