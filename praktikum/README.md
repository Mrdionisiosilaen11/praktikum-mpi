# Laporan Praktikum: Message Passing Interface (MPI)

Repositori ini berisi laporan dan kode sumber untuk tugas praktikum Komputasi Paralel dan Terdistribusi yang berfokus pada konsep **Message Passing Interface (MPI)** menggunakan pustaka `mpi4py` di Python.

### Informasi Mahasiswa

- **Nama**: Dionisio Silaen
- **NPM**: 237006011
- **Kelas**: A

### Deskripsi Singkat

Praktikum ini terdiri dari lima bagian yang dirancang untuk memahami mekanisme komunikasi dasar antar proses dalam model komputasi paralel. Konsep-konsep utama yang dieksplorasi meliputi:
- **Scatter**: Distribusi data dari satu proses ke semua proses.
- **Gather**: Pengumpulan data dari semua proses ke satu proses.
- **Reduce**: Agregasi data dengan operasi (seperti MAX atau SUM) ke satu proses.
- **Allreduce**: Agregasi data di mana semua proses menerima hasil akhirnya.

### Persyaratan

1.  **Python 3.x**
2.  **Pustaka Python**:
    ```sh
    pip install mpi4py numpy
    ```
3.  **Implementasi MPI (untuk Windows)**:
    - **Microsoft MPI**, yang dapat diunduh dari [situs resmi Microsoft](https://learn.microsoft.com/en-us/message-passing-interface/microsoft-mpi). 
    
    Pastikan untuk menginstal **kedua file**: `msmpisdk.msi` dan `MSMpiSetup.exe`.

### Cara Menjalankan

Semua file Python dalam praktikum ini harus dijalankan menggunakan `mpiexec` dari terminal (Command Prompt atau PowerShell).

**Format Perintah Umum:**
```sh
mpiexec -n <jumlah_proses> python <nama_file.py>
```
Contoh untuk menjalankan praktikum pertama dengan 4 proses:
```sh
mpiexec -n 4 python praktikum1.py
```

---

## Hasil dan Analisis

### Tugas Praktikum 1: Scatter Sederhana

#### Tabel Hasil
| Rank | Data Diterima |
| :--- | :------------ |
| 0    | 10            |
| 1    | 20            |
| 2    | 30            |
| 3    | 40            |

#### Jawaban Diskusi
*   **Apa output yang dihasilkan tiap proses?**
    Setiap proses dengan `rank i` menerima elemen ke-`i` dari list data awal. `Rank 0` menerima 10, `rank 1` menerima 20, `rank 2` menerima 30, dan `rank 3` menerima 40.

*   **Mengapa urutannya bisa berbeda saat dicetak?**
    Karena proses-proses berjalan secara paralel dan independen. Sistem operasi menentukan urutan eksekusi secara non-deterministik (tidak bisa diprediksi). Ditambah lagi dengan *buffering stdout* (output ditampung sementara), urutan pesan yang muncul di layar menjadi tidak menentu.

### Tugas Praktikum 2: Gather Sederhana

#### Tabel Hasil
| Proses | Hasil List di Rank 0    |
| :----- | :---------------------- |
| 4      | `[0, 5, 10, 15]`        |
| 6      | `[0, 5, 10, 15, 20, 25]` |

#### Jawaban Diskusi
*   **Apa isi list hasil di proses 0 jika ada 4 proses?**
    Listnya adalah `[0, 5, 10, 15]`.

*   **Bagaimana hasilnya jika jumlah proses = 6?**
    Hasilnya menjadi `[0, 5, 10, 15, 20, 25]`.

*   **Jelaskan mengapa urutan elemen sesuai rank.**
    Operasi `gather` dalam MPI dirancang untuk mengumpulkan data secara terurut. Data dari `rank i` akan selalu ditempatkan pada `indeks ke-i` di dalam list hasil, memastikan urutan yang dapat diprediksi.

### Tugas Praktikum 3: Scatter + Gather (Kombinasi)

#### Tabel Hasil (untuk input `[1, 2, 3, 4]`)
| Rank | Input Diterima | Output (Kuadrat) |
| :--- | :------------- | :--------------- |
| 0    | 1              | 1                |
| 1    | 2              | 4                |
| 2    | 3              | 9                |
| 3    | 4              | 16               |

#### Jawaban Diskusi
1.  **Apa hasil akhir yang dikumpulkan di proses 0 untuk `[1,2,3,4]`?**
    Hasilnya adalah list `[1, 4, 9, 16]`.

2.  **Bagaimana jika list awal diganti `[2,4,6,8]`?**
    Hasilnya menjadi `[4, 16, 36, 64]`.

3.  **Jelaskan korespondensi indeks (rank → posisi data).**
    Ada korespondensi satu-satu yang sempurna. Elemen `data[i]` dikirim ke `rank i`, dikomputasi, dan hasilnya dikumpulkan kembali ke `hasil[i]`. Posisi data terjaga di seluruh proses.

### Tugas Praktikum 4: Hitung Jumlah dengan Scatter + Gather (Bonus)

#### Tabel Hasil
| Rank | Input Diterima | Output (x2) Dikirim |
| :--- | :------------- | :------------------ |
| 0    | 5              | 10                  |
| 1    | 10             | 20                  |
| 2    | 15             | 30                  |
| 3    | 20             | 40                  |

#### Jawaban Singkat (Validasi)
`Total = 100` karena `(2×5)+(2×10)+(2×15)+(2×20) = 10+20+30+40 = 100`. Hasil komputasi terdistribusi sudah valid.

### Tugas Praktikum 5: Reduce vs Allreduce

#### Tabel Hasil
| Bagian | Metrik          | Nilai       |
| :----- | :-------------- | :---------- |
| A      | MAX (Reduce)    | 24          |
| B      | SUM (Allreduce) | 10          |
| B      | AVG (SUM/Size)  | 2.50        |
| C      | TOTAL (Allreduce) | 1993,195672
  |


#### Jawaban Diskusi
1.  **Jelaskan perbedaan konseptual & praktis Reduce vs Allreduce.**
    *   **Konseptual**: `Reduce` adalah agregasi *many-to-one* (hasil hanya di root), sedangkan `Allreduce` adalah agregasi *many-to-all* (hasil diketahui semua proses).
    *   **Praktis**: Gunakan `Reduce` saat hanya proses master yang butuh hasil akhir. Gunakan `Allreduce` saat semua proses butuh hasil global untuk melanjutkan perhitungan mereka.

2.  **Mengapa MAX (fungsi naik terhadap rank) memunculkan nilai terbesar di rank terbesar?**
    Karena formula `my_val = rank * 7 + 3` adalah fungsi yang nilainya selalu naik seiring kenaikan `rank`. Proses dengan `rank` tertinggi pasti akan memiliki nilai `my_val` terbesar.

3.  **Mengapa Allreduce efisien untuk agregasi besar?**
    Karena `Allreduce` meminimalkan transfer data. Daripada mengirim seluruh array (misal, 1000 angka), setiap proses hanya mengirim hasil komputasi lokalnya (misal, 1 angka `local_sum`). Ini mengurangi lalu lintas data secara drastis, membuatnya jauh lebih efisien dan skalabel.

---


```