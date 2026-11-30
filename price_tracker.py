LOKASI = __file__.replace("\\", "/")
FOLDER = LOKASI[:LOKASI.rfind("/") + 1]
FILE = FOLDER + "data_harga.txt"
LAPORAN = "laporan_harga.txt"
KOLOM = ["id", "kategori", "barang", "toko", "harga"]


def baca():
    data = []
    salah = 0
    try:
        with open(FILE, "r", encoding="utf-8-sig") as f:
            for baris in f:
                if baris.strip() == "":
                    continue
                p = baris.strip().split("|")
                try:
                    d = dict(zip(KOLOM, p))
                    d["id"] = int(d["id"])
                    d["harga"] = int(d["harga"])
                    if len(p) != 5:
                        raise ValueError
                    data.append(d)
                except (ValueError, KeyError):
                    salah += 1
    except FileNotFoundError:
        print(f"File data tidak ditemukan: {FILE}")
    if salah > 0:
        print(f"{salah} baris dilewati karena formatnya salah.")
        print("Format yang benar: id|kategori|barang|toko|harga")
    return data


def simpan(data):
    with open(FILE, "w", encoding="utf-8") as f:
        for d in data:
            f.write("|".join(str(d[k]) for k in KOLOM) + "\n")


def rp(n):
    return "Rp" + f"{n:,}".replace(",", ".")


def minta(pesan, kosong=False):
    while True:
        t = input(pesan).strip().replace("|", "-")
        if t != "" or kosong:
            return t
        print("Tidak boleh kosong.")


def minta_harga(pesan, kosong=False):
    while True:
        t = input(pesan).strip().lower().replace("rp", "").replace(".", "")
        if t == "" and kosong:
            return None
        if t.isdigit() and int(t) > 0:
            return int(t)
        print("Harga harus angka positif, contoh: 15000")


def urutkan(data, kunci, turun=False):
    h = data[:]
    for i in range(1, len(h)):
        x = h[i]
        j = i - 1
        while j >= 0 and ((kunci(h[j]) < kunci(x)) if turun else (kunci(h[j]) > kunci(x))):
            h[j + 1] = h[j]
            j -= 1
        h[j + 1] = x
    return h


def cari_id(data, target):
    h = urutkan(data, lambda d: d["id"])
    kiri, kanan = 0, len(h) - 1
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if h[tengah]["id"] == target:
            return h[tengah]
        if h[tengah]["id"] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return None


def tabel(daftar):
    if not daftar:
        print("Data tidak ditemukan.")
        return
    print("=" * 76)
    print(f"{'ID':<4}{'Kategori':<16}{'Barang':<22}{'Toko':<24}{'Harga':>10}")
    print("-" * 76)
    for d in daftar:
        print(f"{d['id']:<4}{d['kategori'][:15]:<16}{d['barang'][:21]:<22}"
              f"{d['toko'][:23]:<24}{rp(d['harga']):>10}")
    print("=" * 76)
    print(f"Jumlah data: {len(daftar)}")


def daftar_barang(data):
    unik = {d["barang"].lower(): d["barang"] for d in data}
    return urutkan(list(unik.values()), lambda x: x.lower())


def terbaru(data, nama):
    terakhir = {}
    for d in urutkan(data, lambda d: d["id"]):
        if d["barang"].lower() == nama.lower():
            terakhir[d["toko"]] = d
    return urutkan(list(terakhir.values()), lambda d: d["harga"])


def pilih_barang(data):
    daftar = daftar_barang(data)
    if not daftar:
        print("Belum ada data.")
        return None
    for i, nama in enumerate(daftar, 1):
        print(f"{i}. {nama}")
    p = input("Pilih nomor: ").strip()
    if p.isdigit() and 1 <= int(p) <= len(daftar):
        return daftar[int(p) - 1]
    print("Pilihan tidak valid.")
    return None


def tambah(data):
    print("\nTAMBAH DATA")
    kategori_ada = sorted({d["kategori"] for d in data})
    print("Kategori yang ada:", ", ".join(kategori_ada))
    baru = {
        "id": max([d["id"] for d in data], default=0) + 1,
        "kategori": minta("Kategori    : ").title(),
        "barang": minta("Nama barang : ").title(),
        "toko": minta("Nama toko   : ").title(),
        "harga": minta_harga("Harga       : "),
    }
    data.append(baru)
    simpan(data)
    print(f"Data tersimpan dengan ID {baru['id']}.")


def lihat(data):
    print("\nLIHAT DATA")
    print("1. ID  2. Barang  3. Termurah  4. Termahal  5. Kategori  6. Toko")
    urut = {
        "2": (lambda d: d["barang"].lower(), False),
        "3": (lambda d: d["harga"], False),
        "4": (lambda d: d["harga"], True),
        "5": (lambda d: d["kategori"].lower(), False),
        "6": (lambda d: d["toko"].lower(), False),
    }
    kunci, turun = urut.get(input("Urutkan [1-6]: ").strip(), (lambda d: d["id"], False))
    tabel(urutkan(data, kunci, turun))


def cari(data):
    print("\nCARI DATA")
    p = input("1. Kata kunci  2. ID : ").strip()
    if p == "1":
        kata = minta("Kata kunci: ").lower()
        hasil = [d for d in data if kata in (d["barang"] + d["toko"] + d["kategori"]).lower()]
        tabel(urutkan(hasil, lambda d: d["harga"]))
    elif p == "2":
        t = input("ID: ").strip()
        d = cari_id(data, int(t)) if t.isdigit() else None
        tabel([d] if d else [])


def ubah(data):
    print("\nUBAH DATA")
    tabel(urutkan(data, lambda d: d["id"]))
    t = input("ID yang diubah: ").strip()
    d = cari_id(data, int(t)) if t.isdigit() else None
    if d is None:
        print("ID tidak ditemukan.")
        return
    print("Kosongkan jika tidak diubah.")
    for k in ["kategori", "barang", "toko"]:
        baru = minta(f"{k.title()} [{d[k]}]: ", True)
        if baru:
            d[k] = baru.title()
    harga = minta_harga(f"Harga [{d['harga']}]: ", True)
    d["harga"] = harga or d["harga"]
    simpan(data)
    print("Data berhasil diubah.")


def hapus(data):
    print("\nHAPUS DATA")
    tabel(urutkan(data, lambda d: d["id"]))
    t = input("ID yang dihapus: ").strip()
    d = cari_id(data, int(t)) if t.isdigit() else None
    if d is None:
        print("ID tidak ditemukan.")
    elif input(f"Hapus {d['barang']} di {d['toko']}? (y/n): ").lower() == "y":
        data.remove(d)
        simpan(data)
        print("Data berhasil dihapus.")


def bandingkan(data):
    print("\nBANDINGKAN HARGA")
    nama = pilih_barang(data)
    if nama is None:
        return
    daftar = terbaru(data, nama)
    murah, mahal = daftar[0], daftar[-1]
    print(f"\n{nama} (harga terbaru tiap toko)")
    print("-" * 56)
    for i, d in enumerate(daftar, 1):
        selisih = d["harga"] - murah["harga"]
        print(f"{i}. {d['toko']:<24}{rp(d['harga']):>10}  "
              f"{'+' + rp(selisih) if selisih else '(termurah)'}")
    print("-" * 56)
    if len(daftar) > 1:
        hemat = mahal["harga"] - murah["harga"]
        print(f"Beli di {murah['toko']}, hemat {rp(hemat)} ({hemat / mahal['harga'] * 100:.1f}%)")


def riwayat(data):
    print("\nRIWAYAT HARGA")
    nama = pilih_barang(data)
    if nama is None:
        return
    print("Toko:", ", ".join(sorted({d["toko"] for d in data if d["barang"].lower() == nama.lower()})))
    toko = minta("Nama toko: ").lower()
    hasil = [d for d in data if d["barang"].lower() == nama.lower() and d["toko"].lower() == toko]
    hasil = urutkan(hasil, lambda d: d["id"])
    if not hasil:
        print("Riwayat tidak ditemukan.")
        return
    sebelum = None
    for i, d in enumerate(hasil, 1):
        ket = ""
        if sebelum is not None:
            beda = d["harga"] - sebelum
            ket = f"naik {rp(beda)}" if beda > 0 else f"turun {rp(-beda)}" if beda < 0 else "tetap"
        print(f"Catatan {i} (ID {d['id']})  {rp(d['harga']):>10}  {ket}")
        sebelum = d["harga"]
    semua = [d["harga"] for d in hasil]
    print(f"Terendah {rp(min(semua))} | Tertinggi {rp(max(semua))} | "
          f"Rata-rata {rp(round(sum(semua) / len(semua)))}")


def statistik(data):
    print("\nSTATISTIK TOKO PALING HEMAT")
    skor = {}
    for nama in daftar_barang(data):
        daftar = terbaru(data, nama)
        if len(daftar) < 2:
            continue
        for d in daftar:
            skor.setdefault(d["toko"], [0, 0])[1] += 1
        skor[daftar[0]["toko"]][0] += 1
    if not skor:
        print("Data belum cukup, satu barang minimal ada di 2 toko.")
        return
    print("-" * 52)
    peringkat = urutkan(list(skor.items()), lambda x: (x[1][0], -x[1][1]), True)
    for i, (toko, (menang, total)) in enumerate(peringkat, 1):
        print(f"{i}. {toko:<26} termurah {menang} dari {total} barang")
    print("-" * 52)


def ekspor(data):
    with open(LAPORAN, "w", encoding="utf-8") as f:
        f.write("LAPORAN PERBANDINGAN HARGA\n" + "=" * 40 + "\n\n")
        for nama in daftar_barang(data):
            f.write(nama + "\n")
            for i, d in enumerate(terbaru(data, nama), 1):
                f.write(f"  {i}. {d['toko']:<24}{rp(d['harga']):>10}\n")
            f.write("\n")
    print(f"Laporan tersimpan di {LAPORAN}")


def main():
    data = baca()
    menu = {"1": tambah, "2": lihat, "3": cari, "4": ubah, "5": hapus,
            "6": bandingkan, "7": riwayat, "8": statistik, "9": ekspor}
    nama = ["Tambah data", "Lihat data", "Cari data", "Ubah data", "Hapus data",
            "Bandingkan harga antar toko", "Riwayat harga", "Statistik toko", "Ekspor laporan"]
    while True:
        print("\n" + "=" * 40)
        print("PRICE TRACKER".center(40))
        print("=" * 40)
        for i, n in enumerate(nama, 1):
            print(f"{i}. {n}")
        print("0. Keluar")
        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            break
        if pilih in menu:
            menu[pilih](data)
            input("\nTekan ENTER untuk kembali...")
        else:
            print("Pilihan tidak valid.")


main()
