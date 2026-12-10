# Praktikum 10: Implementasi Binary Search Tree (BST) Kustom & Simulasi Balanced Trees (AVL Rotation)

* **Nama:** Gabriel Wikrama Pangestu
* **NIM:** 250403010011
* **Kelas:** B *(sesuaikan dengan kelasmu)*
* **Mata Kuliah:** INF 105 - Struktur Data

---

## Hasil Eksekusi Program & Unit Test

### 1. Eksekusi `praktikum_10.py`
![Output Praktikum 10](./screenshot_praktikum.png)

### 2. Eksekusi `test_praktikum_10.py` (`unittest`)
![Output Unittest](./screenshot_unittest.png)

---

## Jawaban Pertanyaan Analisis

### Pertanyaan Analisis 1
**Mengapa operasi `inorder_traversal()` pada struktur Binary Search Tree selalu menghasilkan urutan elemen dari kecil ke besar (*ascending*), terlepas dari bagaimana urutan data tersebut pertama kali disisipkan?**

Karena penyisipan pada Binary Search Tree (BST) selalu menegakkan **invarian properti BST** di setiap simpul: seluruh nilai pada *subtree* kiri selalu lebih kecil daripada kunci simpul induk ($\text{left} < \text{parent}$), dan seluruh nilai pada *subtree* kanan selalu lebih besar daripada kunci simpul induk ($\text{right} > \text{parent}$). Algoritma `inorder_traversal()` menelusuri simpul dengan urutan **Left $\rightarrow$ Node (Root) $\rightarrow$ Right** secara rekursif. Akibatnya, seluruh elemen terkecil di sisi kiri dikunjungi terlebih dahulu, diikuti nilai tengah pada induk, lalu nilai yang lebih besar di sisi kanan, sehingga output akhirnya selalu terurut *ascending* tanpa bergantung pada urutan penyisipan awal.

---

### Pertanyaan Analisis 2
**Pada Kasus 3 (penghapusan simpul dengan 2 anak), selain menggunakan In-Order Successor (nilai terkecil di subtree kanan), kita juga dapat menggunakan In-Order Predecessor. Di manakah letak In-Order Predecessor tersebut dan mengapa penggantian dengan salah satu dari keduanya tetap menjaga properti validitas BST?**

* **Letak In-Order Predecessor:** Berada pada **simpul dengan nilai terbesar di *subtree* kiri** dari simpul yang akan dihapus (dapat dicari dengan bergerak satu kali ke `node.left`, lalu menelusuri `current.right` terus-menerus hingga mencapai simpul paling kanan yang tidak memiliki anak kanan).
* **Alasan Validitas BST Tetap Terjaga:**
  1. Jika diganti dengan **In-Order Predecessor** ($P$), $P$ adalah nilai terbesar di *subtree* kiri sehingga nilainya lebih besar dari semua elemen lain di *subtree* kiri, sekaligus tetap lebih kecil dari seluruh elemen di *subtree* kanan.
  2. Jika diganti dengan **In-Order Successor** ($S$), $S$ adalah nilai terkecil di *subtree* kanan sehingga nilainya lebih kecil dari semua elemen lain di *subtree* kanan, sekaligus tetap lebih besar dari seluruh elemen di *subtree* kiri.
  3. Dengan demikian, baik $P$ maupun $S$ berada tepat di batas tengah antara *subtree* kiri dan *subtree* kanan, sehingga menggantikan kunci simpul induk dengan salah satunya tidak melanggar aturan $\text{left} < \text{parent} < \text{right}$.

---

### Pertanyaan Analisis 3
**Jelaskan mengapa pustaka standar modern seperti `std::map` di C++ dan `TreeMap` di Java lebih memilih menggunakan Red-Black Tree dibandingkan AVL Tree untuk struktur penyimpanan key-value umum, meskipun pencarian pada AVL Tree sedikit lebih cepat!**

1. **Biaya Operasi Penulisan (`insert` & `delete`) Lebih Rendah:** AVL Tree menjaga keseimbangan sangat ketat ($|\text{Balance Factor}| \le 1$), sehingga setiap penyisipan atau penghapusan dapat memicu rotasi berantai dari simpul daun hingga ke root ($O(\log N)$ rotasi saat penghapusan). Sebaliknya, Red-Black Tree memiliki aturan keseimbangan yang lebih longgar (tinggi maksimal $2 \log_2(N+1)$) dan menjamin maksimal **2 rotasi** pada operasi `insert` serta maksimal **3 rotasi** pada operasi `delete` (kompleksitas rotasi $O(1)$ teramortisasi).
2. **Keseimbangan Performa General-Purpose:** Pada struktur penyimpanan *key-value* umum seperti `std::map` atau `TreeMap`, beban kerja di dunia nyata merupakan campuran seimbang antara pembacaan (`lookup`) dan pembaruan data (`insert`/`delete`). Sedikit keunggulan pencarian pada AVL Tree sering kali tertutup oleh overhead rotasi berulang saat data sering dimodifikasi, sehingga Red-Black Tree memberikan performa rata-rata keseluruhan (*throughput*) yang lebih stabil dan efisien.