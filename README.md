# Post Manager — Content Dashboard

**Nama**  : Ayu Liza Putri Wiwaha  
**NIM**   : F1D02310003  
**Kelas** : D  

---

## Deskripsi

Post Manager adalah aplikasi desktop berbasis Python yang dibangun menggunakan **Tkinter** sebagai antarmuka grafis (GUI). Aplikasi ini berfungsi sebagai dashboard manajemen konten yang terhubung ke REST API untuk melakukan operasi **CRUD** (Create, Read, Update, Delete) pada data post secara penuh.

---

## Tampilan Aplikasi

### 1. Tampilan Awal

![Tampilan Awal](screenshots/Tampilan Awal.png)

Tampilan awal aplikasi saat pertama kali dijalankan. Sidebar navigasi tersedia di sisi kiri, tabel daftar post ditampilkan di bagian tengah, dan panel detail post berada di sisi kanan.

---

### 2. Detail Post

![Detail Post](screenshots/Detail.png)

Panel detail menampilkan informasi lengkap dari post yang dipilih, meliputi judul, penulis, slug, status, isi konten, dan daftar komentar terkait.

---

### 3. Tambah Post

![Tambah Post](screenshots/Tambah.png)

Formulir untuk menambahkan post baru. Pengguna mengisi judul, isi konten, penulis, slug, dan memilih status publikasi sebelum menyimpan data ke server.

---

### 4. Edit Post

![Edit Post](screenshots/Edit.png)

Formulir edit memuat data post yang sudah ada secara otomatis dan memungkinkan pengguna memperbarui setiap field yang diperlukan.

---

### 5. Hapus Post

![Hapus Post](screenshots/Hapus.png)

Dialog konfirmasi muncul sebelum proses penghapusan dijalankan untuk mencegah penghapusan data yang tidak disengaja.

---

## Fitur

| Fitur | Keterangan |
|---|---|
| Lihat Daftar Post | Menampilkan semua post dalam bentuk tabel interaktif |
| Pencarian Post | Filter post berdasarkan judul atau nama penulis secara real-time |
| Tambah Post | Formulir untuk membuat post baru dengan validasi input |
| Edit Post | Memperbarui data post yang sudah ada |
| Hapus Post | Menghapus post beserta komentar terkait dengan dialog konfirmasi |
| Detail Post | Menampilkan isi konten dan komentar pada panel samping |
| Statistik | Menampilkan total jumlah post di sidebar secara dinamis |

---

## Teknologi

| Komponen | Keterangan |
|---|---|
| Python 3.13.2 | Bahasa pemrograman utama |
| Tkinter / ttk | GUI framework dan komponen tabel (Treeview) |
| requests | HTTP client untuk komunikasi dengan REST API |
| threading | Menjalankan request API di background agar UI tetap responsif |
| re | Validasi format slug menggunakan regular expression |

---

## API Endpoint

Base URL: `https://api.pahrul.my.id/api`

| Method | Endpoint | Fungsi |
|---|---|---|
| `GET` | `/posts` | Mengambil seluruh data post |
| `GET` | `/posts/{id}` | Mengambil detail satu post |
| `POST` | `/posts` | Menambahkan post baru |
| `PUT` | `/posts/{id}` | Memperbarui data post |
| `DELETE` | `/posts/{id}` | Menghapus post |

---

## Struktur Data Post

```json
{
  "id": 1,
  "title": "Judul Post",
  "body": "Isi konten post...",
  "author": "Nama Penulis",
  "slug": "judul-post",
  "status": "published"
}
```

---

## Cara Menjalankan

**1. Install dependensi**

```bash
pip install requests
```

> Tkinter sudah tersedia dalam instalasi Python standar dan tidak memerlukan instalasi tambahan.

**2. Jalankan aplikasi**

```bash
python Tugas_Week10.py
```

---

## Validasi Form

- Seluruh field (title, body, author, slug, status) wajib diisi sebelum data dapat disimpan.
- Slug hanya boleh mengandung huruf kecil, angka, dan karakter `-`.
- Error validasi dari server (HTTP 422) ditampilkan langsung di dalam form.

---
