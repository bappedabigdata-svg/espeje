# esPJ Login CLI

Aplikasi sederhana berbasis CLI untuk mendemonstrasikan menu login esPJ
sesuai dengan tiga jenis pengguna: **Admin**, **Operator** (RenDaLev,
Sekretariat, PPM, PI), dan **Verifikator**.

## Menjalankan aplikasi

Pastikan Python 3 tersedia kemudian jalankan perintah berikut:

```bash
python -m es_pj.cli
```

Masukkan username dan password sesuai contoh di bawah ini untuk melihat hak
akses masing-masing peran.

| Peran        | Username     | Password   | Kewenangan utama                              |
| ------------ | ------------ | ---------- | --------------------------------------------- |
| Admin        | `admin`      | `admin123` | Semua modul esPJ                              |
| RenDaLev     | `rendalev`   | `rendapass`| Pengajuan SPJ dan monitoring anggaran         |
| Sekretariat  | `sekretariat`| `sekretpass`| Pengajuan SPJ dan pelaporan SPJ             |
| PPM          | `ppm`        | `ppmpass`  | Pengajuan SPJ dan persetujuan SPJ             |
| PI           | `pi`         | `pipass`   | Pelaporan SPJ                                 |
| Verifikator  | `verifikator`| `veripass` | Verifikasi SPJ dan monitoring anggaran        |

## Struktur proyek

```
es_pj/
├── __init__.py
├── auth.py   # Definisi peran dan fungsi autentikasi
└── cli.py    # Menu login berbasis terminal
```
