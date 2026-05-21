# T6-Week-11

---

# Nama  : Arya Rayan Utama
# NIM   : F1D02310124
# Kelas : Pemvis C

# Link GitHub : https://github.com/B4R0N9/T6-week11.git

---

# Post Manager — Tugas 5: Threading & REST API

Aplikasi desktop untuk mengelola data post via REST API dengan multi-threading.

---


### 1. Pastikan Python 3.10+ Terinstall
Buka terminal di VSCode (Ctrl+`) lalu ketik:
```
python --version
```
Harus muncul: `Python 3.10.x` atau lebih baru.
Kalau belum install, download dari https://python.org

### 2. Install Library `requests`
Di terminal VSCode, ketik:
```
pip install requests
```
Atau kalau error, coba:
```
pip install -r requirements.txt
```

---

##  Cara Menjalankan

```
python main.py
```

---

##  Struktur File

```
T6-Week-11/
├── main.py           ← File utama (satu-satunya yang perlu dijalankan)
└── requirements.txt  ← Daftar dependensi
```

---

##  Fitur yang Diimplementasikan

| Fitur                        | Status        | Keterangan                                     |
|------------------------------|---------------|------------------------------------------------|
| Tampilkan Daftar Post        | berhasil      | GET /api/posts, tampil di Treeview tabel       |
| Detail Post                  | berhasil      | GET /api/posts/{id} saat klik baris            |
| Tampilkan Comments           | berhasil      | Di panel detail samping                        |
| Tambah Post                  | berhasil      | POST /api/posts dengan form dialog             |
| Edit Post                    | berhasil      | PUT /api/posts/{id} data prefilled             |
| Hapus Post                   | berhasil      | DELETE dengan konfirmasi dialog (cascade)      |
| Multi-Threading              | berhasil      | Semua request di thread terpisah               |
| Loading Status               | berhasil      | Indicator di header bar                        |
| Error Handling               | berhasil      | Timeout, koneksi error, HTTP error             |
| Validasi 422 (slug duplikat) | berhasil      | Pesan error tampil di form                     |
| Search/Filter                | berhasil      | Filter real-time di tabel                      |
| Auto-slug dari Title         | berhasil      | Otomatis terisi saat tambah post baru          |
| Tombol Edit/Hapus            | berhasil      | Hanya aktif saat ada baris terpilih            |

---

##  Endpoint API

| Operasi      | Method | Endpoint              |
|--------------|--------|-----------------------|
| List posts   | GET    | /api/posts            |
| Detail post  | GET    | /api/posts/{id}       |
| Tambah post  | POST   | /api/posts            |
| Edit post    | PUT    | /api/posts/{id}       |
| Hapus post   | DELETE | /api/posts/{id}       |


---

# Hasil Screenshot Program

## Tampilan Awal saat Program pertamakali dijalankan
![alt text](image.png)

---

## Tampilan Detail Post (Klik Post yang ingin dilihat Detailnya)
![alt text](image-1.png)

---

## Tampilan Fitur Tambah Post Baru (Formulir)
![alt text](image-2.png)

---

## Tampilan Fitur Edit Post (klik Post yang ingin di edit)
![alt text](image-3.png)

---

## Tampilan Fitur Hapus Post (klik Post yang ingin dihapus)
![alt text](image-4.png)