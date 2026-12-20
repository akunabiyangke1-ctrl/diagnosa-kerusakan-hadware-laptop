# Sistem Pakar Diagnosa Kerusakan Hardware Laptop (Streamlit)

Metode: Forward Chaining | 29 gejala, 10 kerusakan, 10 kaidah diagnosa, 10 kaidah solusi.

## Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py
```
Browser akan terbuka di http://localhost:8501

## Struktur file
| File | Fungsi |
|---|---|
| `kb.py` | Basis pengetahuan (gejala, kerusakan, rule, solusi) dan mesin inferensi |
| `app.py` | Halaman utama: pilih gejala, diagnosa, jejak inferensi |
| `pages/1_Dashboard.py` | Ringkasan basis pengetahuan dan riwayat konsultasi |
| `pages/2_Basis_Pengetahuan.py` | Tabel gejala, kerusakan, dan kaidah |
| `pages/3_Uji_Coba.py` | Menjalankan kasus uji Bab 5 |

Untuk mengubah atau menambah rule, edit `GEJALA`, `KERUSAKAN`, `RULES`, `SOLUSI` di `kb.py`.
Untuk menambah gejala baru ke tampilan, masukkan juga kodenya ke `KATEGORI`.

## Deploy online (akses dari semua perangkat)
Aplikasi web Streamlit bisa dibuka dari HP, tablet, laptop (Android, iOS, Windows, macOS, Linux) lewat browser.

**Streamlit Community Cloud (gratis)**
1. Upload folder ini ke repository GitHub (publik atau privat).
2. Buka https://share.streamlit.io, login dengan GitHub, klik **Create app**.
3. Pilih repository, branch `main`, main file path `app.py`, lalu **Deploy**.
4. Anda mendapat URL publik `https://<nama-app>.streamlit.app` yang bisa dibagikan.

Catatan: riwayat konsultasi disimpan di `st.session_state` (per sesi browser), jadi hilang saat halaman ditutup.
