# Modul 11 — Destruktor Python

Kumpulan contoh program praktikum untuk mempelajari destruktor (`__del__`), masa hidup objek, lingkup variabel, dan pengelolaan file sederhana menggunakan Python.

Materi ditulis untuk pemula. Setiap berkas dapat dijalankan secara terpisah.

## Tujuan pembelajaran

Setelah mencoba contoh-contoh di folder ini, diharapkan Anda dapat:

- mengenali peran `__init__()` dan `__del__()` pada sebuah kelas;
- memahami bahwa objek tetap ada selama masih memiliki referensi;
- membedakan variabel lokal di dalam fungsi dengan objek yang dikembalikan dari fungsi;
- melihat contoh penggunaan objek untuk menulis dan menutup file;
- memahami mengapa penutupan file sebaiknya dilakukan secara terjamin.

## Daftar berkas

| Berkas | Isi |
| --- | --- |
| `KonsepDestruktor.py` | Membuat objek dan menghapus referensinya menggunakan `del`. |
| `DestruktorSkalaLingkup.py` | Membuat objek di dalam fungsi dan melihat apa yang terjadi saat fungsi selesai. |
| `DestruktorSkalaLingkup2.py` | Mengembalikan objek dari fungsi agar objek tetap dapat digunakan di luar fungsi. |
| `LatihanDestruktor.py` | Contoh destruktor pada kelas simulasi koneksi database. |
| `StudiKasus.py` | Kelas `FileManager` yang membuka, menulis, dan menutup `contoh.txt`. |
| `TugasDestruktor.py` | Kelas `PengelolaFile` yang membuka, menulis, dan menutup `output.txt`. |
| `contoh.txt` | File hasil contoh pada `StudiKasus.py`. |
| `output.txt` | File hasil contoh pada `TugasDestruktor.py`. |

## Konsep utama

### Objek dan kelas

Kelas adalah cetak biru untuk membuat objek. Misalnya, `Contoh("Objek1")` membuat objek dari kelas `Contoh`. Nilai yang diberikan disimpan pada atribut objek, seperti `self.nama`.

### `__init__()`

`__init__()` adalah metode inisialisasi. Python memanggilnya saat objek dibuat. Biasanya metode ini mengatur nilai awal atribut atau menyiapkan sumber daya yang akan dipakai objek.

### `__del__()`

`__del__()` adalah metode khusus yang dapat dipanggil saat objek dibersihkan. Dalam contoh modul ini, metode tersebut mencetak pesan atau menutup file yang dibuka objek.

Waktu pemanggilan `__del__()` tidak selalu dapat dipastikan. `del nama_objek` menghapus referensi dengan nama itu, tetapi objek baru dapat dibersihkan jika tidak ada referensi lain yang masih menunjuk kepadanya. Karena itu, jangan mengandalkan `__del__()` untuk operasi penting yang harus selalu terjadi pada waktu tertentu.

### Lingkup fungsi dan referensi objek

Variabel yang dibuat di dalam fungsi biasanya hanya dapat diakses di fungsi tersebut. Namun, jika fungsi mengembalikan objek dengan `return`, pemanggil dapat menyimpan objek itu dalam variabel lain. Objek tersebut tetap bisa digunakan selama masih ada referensi yang menunjuk kepadanya.

### Membaca contoh pengelolaan file

`StudiKasus.py` dan `TugasDestruktor.py` menggunakan `pathlib.Path` untuk membentuk lokasi file relatif terhadap folder tempat skrip berada. Keduanya membuka file dengan mode `"w"` dan `encoding="utf-8"`.

Mode `"w"` berarti file dibuka untuk ditulis: file akan dibuat jika belum ada, tetapi isi sebelumnya akan diganti jika file sudah ada. Jalankan skrip yang sesuai untuk menghasilkan atau memperbarui `contoh.txt` dan `output.txt`.

## Cara menjalankan

Pastikan Python sudah terpasang, lalu buka terminal pada folder ini dan jalankan satu berkas, misalnya:

```bash
python KonsepDestruktor.py
```

Contoh lain:

```bash
python StudiKasus.py
python TugasDestruktor.py
```

Pada Windows, jika perintah `python` tidak tersedia, coba gunakan `py`, misalnya `py KonsepDestruktor.py`.

Perhatikan pesan yang tercetak di terminal. Jalankan contoh lingkup fungsi sebelum dan sesudah membaca `DestruktorSkalaLingkup2.py` untuk melihat perbedaan saat objek tidak dikembalikan dan saat objek dikembalikan.

## Praktik yang dianjurkan untuk file

Contoh modul menunjukkan bagaimana destruktor dapat menutup file. Untuk kode Python sehari-hari, gunakan pengelola konteks `with` agar file ditutup ketika blok selesai, termasuk saat terjadi kesalahan:

```python
with open("contoh.txt", "w", encoding="utf-8") as file:
    file.write("Ini adalah contoh data.\n")
```

Pola `with` biasanya lebih sederhana dan dapat diandalkan daripada mengandalkan waktu pemanggilan `__del__()`.

## Catatan

- Contoh koneksi database pada `LatihanDestruktor.py` hanya menggunakan teks simulasi; tidak membuat koneksi database sungguhan.
- Program yang membuka file dengan mode `"w"` dapat menimpa isi file hasil yang sudah ada.
- Hasil pesan destruktor dapat berbeda urutan atau waktunya bergantung pada kapan Python membersihkan objek.
