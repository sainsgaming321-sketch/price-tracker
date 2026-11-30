# Price Tracker

Aplikasi terminal berbasis Python untuk mencatat dan membandingkan harga barang di beberapa toko. Project UAS praktikum Dasar Pemrograman.

Data contoh berisi harga kebutuhan sehari-hari di toko dan pasar wilayah Kota Bogor (Dramaga, Pasar Anyar, dan sekitarnya). Pengguna dapat menyimpan harga barang dari berbagai toko, lalu aplikasi menampilkan toko termurah, selisih harga, persen penghematan, riwayat kenaikan atau penurunan harga, dan peringkat toko yang paling hemat. Seluruh data disimpan di file teks.

## Pembagian Tugas

| Anggota | Persentase | Tugas |
|---------|------------|-------|
| Rian | 40% | Struktur data, baca dan simpan file `data_harga.txt`, insertion sort, binary search, dan fitur CRUD (tambah, lihat, cari, ubah, hapus) |
| Aisyah | 30% | Perbandingan harga antar toko, riwayat kenaikan atau penurunan harga, dan statistik toko paling hemat |
| Mutiah | 30% | Validasi input, format Rupiah, ekspor laporan ke `laporan_harga.txt`, penyusunan dataset, dan dokumentasi |

## Struktur Folder

```
price-tracker/
├── price_tracker.py
├── data_harga.txt
├── laporan_harga.txt
└── README.md
```

| File | Keterangan |
|------|------------|
| `price_tracker.py` | Kode utama aplikasi |
| `data_harga.txt` | Penyimpanan data harga barang |
| `laporan_harga.txt` | Hasil ekspor laporan perbandingan harga (menu 9) |
| `README.md` | Dokumentasi project |

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
   ```
   python --version
   ```
2. Unduh project ini dari GitHub, atau clone dengan perintah:
   ```
   git clone https://github.com/sainsgaming321-sketch/price-tracker.git
   cd price-tracker
   ```
3. Pastikan `price_tracker.py` dan `data_harga.txt` berada di folder yang sama, lalu jalankan:
   ```
   python price_tracker.py
   ```

Tidak perlu menginstal library tambahan.

## Menu

| No | Menu | Keterangan |
|----|------|------------|
| 1 | Tambah data | Menambah harga barang di suatu toko (Create) |
| 2 | Lihat data | Menampilkan semua data dengan 6 pilihan pengurutan (Read) |
| 3 | Cari data | Pencarian berdasarkan kata kunci atau ID |
| 4 | Ubah data | Mengubah kategori, barang, toko, atau harga (Update) |
| 5 | Hapus data | Menghapus data berdasarkan ID dengan konfirmasi (Delete) |
| 6 | Bandingkan harga antar toko | Menampilkan toko termurah dan jumlah penghematan |
| 7 | Riwayat harga | Perubahan harga suatu barang di satu toko berdasarkan urutan ID |
| 8 | Statistik toko | Peringkat toko yang paling sering termurah |
| 9 | Ekspor laporan | Membuat file `laporan_harga.txt` |
| 0 | Keluar | Menutup program |

## Format Data

Setiap baris di `data_harga.txt` berisi satu data dengan pemisah `|`:

```
id|kategori|barang|toko|harga
```

Contoh:

```
1|Mie Instan|Indomie Goreng|Indomaret|3500
```

Harga terbaru suatu barang di sebuah toko ditentukan dari ID terbesar, sehingga data yang dicatat belakangan dianggap lebih baru.

## Penerapan Materi Praktikum

| Materi | Penerapan |
|--------|-----------|
| Tipe data koleksi | List of dictionary untuk menyimpan data, dictionary untuk mengelompokkan harga dan menghitung skor toko, set untuk kategori dan toko yang unik, tuple saat membaca pasangan data pada perulangan |
| Fungsi | Program dibagi menjadi fungsi untuk file, input, sorting, searching, dan setiap menu |
| Searching | Pencarian kata kunci secara berurutan (linear) dan binary search untuk ID |
| Sorting | Insertion sort buatan sendiri pada fungsi `urutkan`, tanpa fungsi sorting bawaan |
| String | Memecah baris file dengan `split`, merapikan teks dengan `strip`, `lower`, dan `title`, serta menampilkan data dengan f-string |
