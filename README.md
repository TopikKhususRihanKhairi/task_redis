# Redis Demo Project

Project sederhana menggunakan **Flask** dan **Redis** sebagai latihan implementasi Redis pada mata kuliah **Topik Khusus**.

## Tujuan Project

Project ini bertujuan untuk:

- Mempelajari instalasi Redis.
- Menghubungkan aplikasi Flask dengan Redis.
- Melakukan operasi dasar Redis (SET, GET, DELETE, INCR).
- Membuat mini project menggunakan Redis.

---

## Teknologi yang Digunakan

- Python 3.11+
- Flask
- Redis
- redis-py (Python Redis Client)

---

## Struktur Project

```
task_redis/
│
├── app.py
├── README.md
├── requirements.txt
└── venv/
```

---

## Persiapan

### 1. Clone atau Download Project

```bash
git clone <repository>
```

atau buka folder project menggunakan Visual Studio Code.

---

### 2. Membuat Virtual Environment

Windows

```bash
python -m venv venv
```

Aktifkan virtual environment

```bash
venv\Scripts\activate
```

---

### 3. Install Library

```bash
pip install flask redis
```

Simpan dependency

```bash
pip freeze > requirements.txt
```

---

## Menjalankan Redis

Pastikan Redis Server sudah berjalan pada port default **6379**.

Jika menggunakan Docker

```bash
docker run -d --name redis -p 6379:6379 redis
```

Cek koneksi

```bash
docker exec -it redis redis-cli
```

Kemudian

```
PING
```

Jika berhasil akan muncul

```
PONG
```

---

## Menjalankan Aplikasi

Masuk ke folder project

```bash
cd task_redis
```

Aktifkan virtual environment

```bash
venv\Scripts\activate
```

Jalankan aplikasi

```bash
python app.py
```

Aplikasi berjalan pada

```
http://127.0.0.1:5000
```

---

## Operasi Redis

Project ini akan menggunakan beberapa operasi dasar Redis.

| Operasi | Fungsi |
|----------|--------|
| SET | Menyimpan data |
| GET | Mengambil data |
| DELETE | Menghapus data |
| INCR | Menambah nilai counter |

Contoh:

```
SET nama Rihan
GET nama
DEL nama
INCR visitor_count
```

---

## Mini Project

Mini project yang dibuat adalah **Visitor Counter**.

Setiap kali halaman dibuka, Redis akan menambahkan jumlah pengunjung menggunakan perintah:

```
INCR visitor_count
```

Contoh:

Refresh pertama

```
Visitor : 1
```

Refresh kedua

```
Visitor : 2
```

Refresh ketiga

```
Visitor : 3
```

Karena data disimpan di Redis, nilai counter tetap tersimpan selama Redis masih berjalan.

---

## Hasil yang Diharapkan

- Flask berhasil dijalankan.
- Redis berhasil terhubung.
- Data dapat disimpan ke Redis.
- Data dapat dibaca dari Redis.
- Counter bertambah setiap halaman di-refresh.

---

## Author

Nama : Rihan Khairi

Mata Kuliah : Topik Khusus

Program Studi : Teknologi Informasi
