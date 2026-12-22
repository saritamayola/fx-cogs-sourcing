def hitung_hpp(item, jumlah_beli, data_kurs, nama_bank="-", pajak_impor=0.0):
    """Menghitung rincian HPP (Harga + Ongkir + Pajak Impor) dalam IDR."""
    qty = max(jumlah_beli, item["min_order"])
    kurs = data_kurs.get(item["mata_uang"], 1.0)
    
    biaya_barang_idr = (item["harga_satuan"] * qty) * kurs
    ongkir_idr = item["ongkir"] * kurs
    # Pajak impor hanya dikenakan jika barang dari luar negeri (bukan IDR)
    pajak_idr = (biaya_barang_idr + ongkir_idr) * (pajak_impor / 100.0) if item["mata_uang"] != "IDR" else 0.0
    
    total_idr = biaya_barang_idr + ongkir_idr + pajak_idr
    return {
        "nama_bahan": item["nama_bahan"],
        "toko": item["toko_supplier"],
        "negara": item["negara"],
        "valas": item["mata_uang"],
        "bank": "Lokal (IDR)" if item["mata_uang"] == "IDR" else nama_bank,
        "kurs": kurs,
        "qty": qty,
        "biaya_barang": biaya_barang_idr,
        "ongkir": ongkir_idr,
        "pajak": pajak_idr,
        "total_idr": total_idr,
        "hpp_unit": total_idr / qty
    }

def cari_kombinasi_terbaik(nama_bahan, jumlah_beli, daftar_supplier, kurs_bank, pajak_impor=0.0):
    """Mencari kombinasi Toko + Bank termurah untuk satu jenis barang."""
    ringkasan_toko = []
    pemenang = None

    for item in daftar_supplier:
        if item["nama_bahan"].lower() != nama_bahan.lower():
            continue
        terbaik_toko = None
        for bank, rates in kurs_bank.items():
            if bank == "Semua Bank":
                continue
            hasil = hitung_hpp(item, jumlah_beli, rates, bank, pajak_impor)
            if terbaik_toko is None or hasil["hpp_unit"] < terbaik_toko["hpp_unit"]:
                terbaik_toko = hasil
        if terbaik_toko:
            ringkasan_toko.append(terbaik_toko)
            if pemenang is None or terbaik_toko["hpp_unit"] < pemenang["hpp_unit"]:
                pemenang = terbaik_toko

    return ringkasan_toko, pemenang
