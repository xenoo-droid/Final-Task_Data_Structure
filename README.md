# Final-Task_Data_Structure

Tugas Besar Struktur Data: pencarian rute terpendek antar daerah pada graph berbobot tidak berarah. Graph dibangun dengan **Multi Linked List**, dan rute dicari dengan algoritma **Greedy Shortest Path** (Dijkstra). Program berjalan di Command Line Interface (CLI) dan ditulis dengan Python.

![Peta Negara Norwegia](src/norway_map_graph.png)

Gambar di atas adalah data contoh yang disediakan program: 21 kota di Norwegia yang dihubungkan oleh 32 jalan, dengan bobot berupa jarak (km).

## Fitur

- Tambah vertex (nama daerah bebas) dan edge berbobot secara dinamis.
- Hapus vertex beserta semua edge yang terhubung, atau hapus satu edge.
- Tampilkan seluruh graph dalam bentuk adjacency list.
- Cari rute terpendek dari vertex asal ke vertex tujuan. Output berisi:
  - urutan vertex yang dilalui,
  - jarak antar vertex,
  - total jarak.
- Muat data contoh peta Norwegia untuk demo.

## Struktur Repository

```
Tubes/
├── README.md
├── graph_adt.py        # ADT: Edge, Vertex, Stack, PriorityQueue, Graph
├── main.py             # Program utama (menu CLI) dan data contoh
└── src/
    └── norway_map_graph.png
```

## Kebutuhan

- Python 3.8 atau lebih baru.
- Tidak ada library tambahan. Program hanya memakai `heapq` dari standard library.

## Cara Menjalankan

```bash
git clone https://github.com/xenoo-droid/Final-Task_Data_Structure.git
cd Final-Task_Data_Structure
python main.py
```

Pastikan `graph_adt.py` dan `main.py` berada di folder yang sama, karena `main.py` meng-import class `Graph` dari `graph_adt.py`.

## Menu Program

```
===== GRAPH RUTE TERPENDEK =====
1. Tambah vertex
2. Tambah edge
3. Hapus vertex
4. Hapus edge
5. Tampilkan graph
6. Cari rute terpendek
7. Muat data contoh (peta Norwegia)
0. Keluar
```

| Menu | Keterangan |
|---|---|
| 1 | Masukkan jumlah vertex, lalu nama setiap daerah. Nama yang sudah ada ditolak. |
| 2 | Masukkan jumlah edge, lalu untuk setiap edge: vertex 1, vertex 2, dan bobot. Edge otomatis dibuat dua arah. |
| 3 | Menghapus vertex dan semua edge yang menuju vertex tersebut. |
| 4 | Menghapus edge di kedua arah. |
| 5 | Menampilkan setiap vertex beserta tetangga dan bobotnya. |
| 6 | Masukkan vertex asal dan tujuan. Graph harus memiliki minimal 5 vertex. |
| 7 | Memuat 21 vertex dan 32 edge peta Norwegia. |

Aturan input:

- Nama vertex tidak peka huruf besar/kecil (`bergen` sama dengan `Bergen`). Huruf khusus seperti `ø` dan `å` tetap harus diketik persis, misalnya `Tromsø`.
- Bobot harus berupa angka lebih dari 0. Bilangan desimal diperbolehkan.
- Edge ke vertex yang sama dan edge ganda ditolak.

## Panduan Input Manual

Bagian ini membahas cara membuat graph sendiri tanpa data contoh. Sebagai contoh, dipakai 6 daerah dan 8 jalan berikut (bobot dalam km):

```
Kampus ──4── Kos ──9── Stasiun ──6── Terminal
  │           │           │              │
  7           2           3              10
  │           │           │              │
  └───────── Pasar ──5── Mall ───────────┘
```

### Langkah 1: Tambah vertex (menu 1)

Masukkan jumlah vertex, lalu nama setiap daerah satu per satu. Nama boleh mengandung spasi, misalnya `Mo i Rana`.

```
Pilih menu: 1
Jumlah vertex yang akan ditambah: 6
Nama daerah ke-1: Kampus
Vertex 'Kampus' ditambahkan.
Nama daerah ke-2: Kos
Vertex 'Kos' ditambahkan.
Nama daerah ke-3: Pasar
Vertex 'Pasar' ditambahkan.
Nama daerah ke-4: Stasiun
Vertex 'Stasiun' ditambahkan.
Nama daerah ke-5: Mall
Vertex 'Mall' ditambahkan.
Nama daerah ke-6: Terminal
Vertex 'Terminal' ditambahkan.
```

### Langkah 2: Tambah edge (menu 2)

Masukkan jumlah edge. Untuk setiap edge, masukkan dua vertex yang dihubungkan dan bobotnya. Edge cukup diinput satu kali, karena program otomatis membuatnya dua arah. Kedua vertex harus sudah ditambahkan di langkah 1.

```
Pilih menu: 2
Jumlah edge yang akan ditambah: 8
Edge ke-1
  Vertex 1: Kampus
  Vertex 2: Kos
  Bobot   : 4
  Edge ditambahkan.
Edge ke-2
  Vertex 1: Kampus
  Vertex 2: Pasar
  Bobot   : 7
  Edge ditambahkan.
...
Edge ke-8
  Vertex 1: Mall
  Vertex 2: Terminal
  Bobot   : 10
  Edge ditambahkan.
```

Daftar edge lengkap untuk contoh ini:

| Edge ke- | Vertex 1 | Vertex 2 | Bobot |
|---|---|---|---|
| 1 | Kampus | Kos | 4 |
| 2 | Kampus | Pasar | 7 |
| 3 | Kos | Pasar | 2 |
| 4 | Kos | Stasiun | 9 |
| 5 | Pasar | Mall | 5 |
| 6 | Stasiun | Mall | 3 |
| 7 | Stasiun | Terminal | 6 |
| 8 | Mall | Terminal | 10 |

### Langkah 3: Cek graph (menu 5)

Pastikan semua vertex dan edge sudah sesuai sebelum mencari rute.

```
Pilih menu: 5
Kampus -> Pasar(7), Kos(4)
Kos -> Stasiun(9), Pasar(2), Kampus(4)
Pasar -> Mall(5), Kos(2), Kampus(7)
Stasiun -> Terminal(6), Mall(3), Kos(9)
Mall -> Terminal(10), Stasiun(3), Pasar(5)
Terminal -> Mall(10), Stasiun(6)
```

### Langkah 4: Cari rute terpendek (menu 6)

Masukkan vertex asal dan vertex tujuan. Huruf besar/kecil tidak berpengaruh.

```
Pilih menu: 6
Vertex asal  : kampus
Vertex tujuan: terminal

=== RUTE TERPENDEK ===
Kampus -> Kos -> Stasiun -> Terminal

Jarak antar vertex:
  Kampus -> Kos : 4
  Kos -> Stasiun : 9
  Stasiun -> Terminal : 6

Total jarak: 19
```

### Langkah 5 (opsional): Ubah graph lalu cari ulang

Graph bisa diubah kapan saja lewat menu 1 sampai 4. Contoh berikut menghapus jalan Kos - Stasiun, sehingga rute terpendek berpindah lewat Pasar dan Mall.

```
Pilih menu: 4
Vertex 1: Kos
Vertex 2: Stasiun
Edge dihapus.

Pilih menu: 6
Vertex asal  : Kampus
Vertex tujuan: Terminal

=== RUTE TERPENDEK ===
Kampus -> Kos -> Pasar -> Mall -> Stasiun -> Terminal

Jarak antar vertex:
  Kampus -> Kos : 4
  Kos -> Pasar : 2
  Pasar -> Mall : 5
  Mall -> Stasiun : 3
  Stasiun -> Terminal : 6

Total jarak: 20
```

Menu 3 (hapus vertex) juga menghapus semua edge yang terhubung ke vertex tersebut. Jika vertex itu ditambahkan lagi, edge-nya harus diinput ulang lewat menu 2.

### Pesan Kesalahan

| Kondisi | Pesan program | Yang harus dilakukan |
|---|---|---|
| Nama vertex sudah ada | `Vertex 'kos' sudah ada.` | Pakai nama lain. Ingat, `kos` dan `Kos` dianggap sama. |
| Nama kosong | `Nama tidak boleh kosong.` | Ketik nama lalu tekan Enter. |
| Vertex pada edge belum ada | `Gagal: Vertex tidak ditemukan.` | Tambahkan vertex dulu lewat menu 1. |
| Edge ke vertex yang sama | `Gagal: Edge tidak boleh ke vertex yang sama.` | Pilih dua vertex yang berbeda. |
| Edge sudah ada | `Gagal: Edge sudah ada.` | Hapus edge lama lewat menu 4 jika bobot ingin diganti. |
| Bobot bukan angka atau tidak lebih dari 0 | `Bobot harus angka lebih dari 0.` | Program meminta ulang. Masukkan angka positif. |
| Vertex kurang dari 5 saat mencari rute | `Graph minimal harus punya 5 vertex.` | Tambah vertex lewat menu 1. |
| Vertex asal/tujuan tidak ada | `Vertex asal/tujuan tidak ditemukan.` | Cek nama lewat menu 5. |
| Tidak ada jalan yang menghubungkan | `Tidak ada jalur yang menghubungkan kedua vertex.` | Tambah edge yang menyambungkan kedua bagian graph. |

## Struktur Data

### Multi Linked List

Graph disimpan sebagai multi linked list (adjacency list):

- **List vertex**: single linked list. `Graph.first` menunjuk vertex pertama, dan setiap `Vertex` menunjuk vertex berikutnya lewat `next`.
- **List edge**: setiap `Vertex` memiliki single linked list edge sendiri yang dimulai dari `first_edge`. Setiap `Edge` menyimpan vertex tujuan, bobot, dan `next`.

```
Graph.first
   │
   ▼
[Bergen] ──first_edge──► (Stavanger,210) ► (Drammen,440) ► (Lillehammer,430) ► (Førde,175)
   │ next
   ▼
[Oslo]   ──first_edge──► (Fredrikstad,90) ► (Drammen,43) ► (Hamar,126) ► (Lillehammer,185)
   │ next
   ▼
  ...
```

Edge baru disisipkan di awal list (insert first), sehingga urutan tetangga yang tampil terbalik dari urutan input.

### Tipe Bentukan

| Class | Atribut | Fungsi |
|---|---|---|
| `Edge` | `vertex`, `weight`, `next` | Elemen list edge |
| `Vertex` | `name`, `first_edge`, `next`, `dist`, `prev`, `visited` | Elemen list vertex. `dist`, `prev`, dan `visited` dipakai saat mencari rute. |
| `Stack` | `items` | Menyusun urutan rute dari asal ke tujuan |
| `PriorityQueue` | `queue`, `index` | Memilih vertex dengan jarak sementara terkecil (berbasis `heapq`) |
| `Graph` | `first` | ADT graph dan semua operasinya |

### Operasi pada `Graph`

| Method | Keterangan |
|---|---|
| `find_vertex(name)` | Mencari vertex berdasarkan nama |
| `add_vertex(name)` | Menambah vertex di akhir list vertex |
| `delete_vertex(name)` | Menghapus vertex dan semua edge yang terhubung |
| `find_edge(v_from, v_to)` | Mencari edge dari satu vertex ke vertex lain |
| `add_edge(name1, name2, weight)` | Menambah edge tidak berarah (dua arah) |
| `delete_edge(name1, name2)` | Menghapus edge di kedua arah |
| `count_vertex()` | Menghitung jumlah vertex |
| `show()` | Menampilkan graph |
| `shortest_path(start_name, end_name)` | Mengembalikan rute terpendek dan total jarak |

## Algoritma Greedy Shortest Path

1. Set `dist` semua vertex ke tak hingga, lalu set `dist` vertex asal ke 0.
2. Masukkan vertex asal ke priority queue.
3. Ambil vertex dengan `dist` terkecil dari priority queue. Langkah ini adalah pilihan greedy.
4. Untuk setiap tetangga yang belum dikunjungi, hitung `dist` baru melalui vertex tersebut. Jika lebih kecil, perbarui `dist` dan `prev`, lalu masukkan tetangga ke priority queue.
5. Ulangi langkah 3 dan 4 sampai vertex tujuan diambil atau priority queue kosong.
6. Telusuri `prev` dari vertex tujuan ke vertex asal sambil melakukan push ke stack. Pop stack untuk mendapatkan urutan rute dari asal ke tujuan.

Jika vertex tujuan tidak dapat dicapai, program menampilkan pesan bahwa tidak ada jalur.

## Contoh Penggunaan

Input: menu `7`, lalu menu `6` dengan asal `Bergen` dan tujuan `Hamar`.

```
=== RUTE TERPENDEK ===
Bergen -> Lillehammer -> Hamar

Jarak antar vertex:
  Bergen -> Lillehammer : 430
  Lillehammer -> Hamar : 60

Total jarak: 490
```

### Proses Pencarian

| Step | Vertex diambil (dist) | Perubahan `dist` |
|---|---|---|
| 1 | Bergen (0) | Førde 175, Stavanger 210, Lillehammer 430, Drammen 440 |
| 2 | Førde (175) | Ålesund 385 |
| 3 | Stavanger (210) | Kristiansand 445 |
| 4 | Ålesund (385) | Molde 470 |
| 5 | Lillehammer (430) | Hamar 490, Oslo 615, Røros 675, Trondheim 745 |
| 6 | Drammen (440) | Oslo 615 menjadi 483, Skien 540, Fredrikstad 545 |
| 7 | Kristiansand (445) | Tidak ada perubahan |
| 8 | Molde (470) | Trondheim 745 menjadi 690 |
| 9 | Oslo (483) | Tidak ada perubahan. Jalur Oslo ke Hamar (609) lebih panjang dari 490. |
| 10 | Hamar (490) | Vertex tujuan tercapai, pencarian berhenti |

Penyusunan rute dengan stack:

```
push: Hamar, Lillehammer, Bergen
pop : Bergen      -> jarak 0
pop : Lillehammer -> jarak 430
pop : Hamar       -> jarak 60
```

## Data Contoh

| Edge | Bobot | Edge | Bobot |
|---|---|---|---|
| Alta - Kirkenes | 465 | Røros - Hamar | 260 |
| Alta - Tromsø | 300 | Førde - Lillehammer | 340 |
| Tromsø - Narvik | 235 | Førde - Bergen | 175 |
| Narvik - Bodø | 300 | Lillehammer - Hamar | 60 |
| Bodø - Mo i Rana | 230 | Lillehammer - Bergen | 430 |
| Mo i Rana - Steinkjer | 355 | Lillehammer - Drammen | 205 |
| Steinkjer - Trondheim | 120 | Lillehammer - Oslo | 185 |
| Trondheim - Molde | 220 | Hamar - Oslo | 126 |
| Trondheim - Røros | 155 | Bergen - Drammen | 440 |
| Trondheim - Lillehammer | 315 | Bergen - Stavanger | 210 |
| Molde - Ålesund | 85 | Drammen - Oslo | 43 |
| Ålesund - Førde | 210 | Drammen - Skien | 100 |
| Ålesund - Lillehammer | 345 | Drammen - Fredrikstad | 105 |
| Røros - Lillehammer | 245 | Drammen - Stavanger | 455 |
| Oslo - Fredrikstad | 90 | Skien - Fredrikstad | 145 |
| Skien - Kristiansand | 210 | Stavanger - Kristiansand | 235 |

## Referensi

- Materi praktikum: [rfirmn/python-data-structure](https://github.com/rfirmn/python-data-structure), modul Stack, Queue, Multi Linked List, dan Graph.
