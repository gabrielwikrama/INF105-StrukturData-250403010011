# Laporan Praktikum 09 - Struktur Data (INF105)
**Topik:** Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

* **Nama:** Gabriel Wikrama Pangestu
* **NIM:** 250403010011
* **Kelas:** [Truktur Data]

---

## Hasil Eksekusi Program & Unit Test
*(Tempelkan screenshot hasil running `praktikum_09.py` dan `unittest` di sini, misalnya dengan mengunggah gambar ke folder `pertemuan-09` lalu menuliskan `![Hasil Eksekusi](nama_file_screenshot.png)`)*

---

## Jawaban Pertanyaan Analisis

### 1. Kategori Binary Tree (Tugas 1)
Pohon yang dibangun pada Tugas 1 (Root `A`, anak `B` dan `C`, cucu `D`, `E` di bawah `B`, serta `F` sebagai anak kanan `C`) termasuk **General Binary Tree** (tidak termasuk *Full*, *Complete*, *Perfect*, maupun *Skewed Binary Tree*).
* **Bukan Full Binary Tree:** Simpul `C` hanya memiliki satu anak (anak kanan `F`, tanpa anak kiri), padahal syarat *Full Binary Tree* mewajibkan setiap simpul memiliki tepat 0 atau 2 anak.
* **Bukan Complete Binary Tree:** Pada level terakhir (level 2), pengisian simpul tidak rapat dari kiri ke kanan karena posisi anak kiri dari `C` kosong sementara anak kanannya (`F`) terisi.
* **Bukan Perfect Binary Tree:** Simpul internal `C` tidak memiliki dua anak dan daun tidak seluruhnya penuh pada level terakhir.
* **Bukan Skewed Binary Tree:** Pohon bercabang ke kedua arah (kiri dan kanan), tidak condong ke satu sisi saja.

### 2. Mengapa Kalkulasi Ukuran & Penghapusan Direktori Menggunakan Post-Order Traversal (Tugas 2)
Algoritma penghitungan ukuran total folder maupun penghapusan direktori wajib menggunakan pola **Post-Order Traversal (Left -> Right -> Node)** karena adanya ketergantungan (*dependency*) dari simpul anak (*child*) ke simpul induk (*parent*):
* **Pada Kalkulasi Ukuran:** Ukuran sebuah direktori induk merupakan akumulasi dari ukuran seluruh berkas dan subdirektori di dalamnya. Oleh karena itu, sistem harus menelusuri dan menghitung ukuran seluruh *subtree* kiri dan kanan terlebih dahulu sebelum menjumlahkannya ke simpul induk.
* **Pada Penghapusan Direktori (`rm -rf`):** Sistem operasi tidak dapat menghapus sebuah folder induk sebelum seluruh berkas dan subdirektori di dalamnya dihapus terlebih dahulu. Jika menggunakan *Pre-Order* (menghapus induk lebih dulu), referensi ke simpul anak akan hilang sehingga menyebabkan *memory leak* atau berkas yatim (*orphaned files*).

### 3. Keunikan Rekonstruksi Pohon dari Pre-Order dan Post-Order Tanpa In-Order (Tugas 3)
**Tidak dapat direkonstruksi secara unik** apabila pohon memiliki simpul yang hanya mempunyai satu anak (*single child*). Urutan *Pre-Order* dan *Post-Order* hanya memberi tahu posisi *Root* (awal dan akhir), tetapi tanpa *In-Order*, kita tidak bisa memastikan apakah sebuah anak tunggal berada di cabang kiri (*left child*) atau cabang kanan (*right child*).

**Contoh dua pohon berbeda dengan urutan traversal yang identik:**
* **Pohon 1 (Condong Kiri):** `A` sebagai root, `B` sebagai anak kiri dari `A`.
* **Pohon 2 (Condong Kanan):** `A` sebagai root, `B` sebagai anak kanan dari `A`.

Kedua pohon yang berbeda struktur tersebut menghasilkan urutan traversal yang sama persis:
* **Pre-Order (NLR):** `['A', 'B']`
* **Post-Order (LRN):** `['B', 'A']`