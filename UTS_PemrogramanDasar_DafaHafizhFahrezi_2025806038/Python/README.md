### Berkas 2: Untuk Folder `/Python/README.md`
[file-tag: code-generated-file-0-1779357639664778892]

```markdown
# Tugas Pemrograman Dasar - Modul Python (Soal 2, 3, & 4)

Folder ini berisi implementasi solusi berskala modular menggunakan bahasa pemrograman Python untuk Soal 2 (Game), Soal 3 (Analisis Teks), dan Soal 4 (Integrasi & Konversi Format Data).

---

##  Struktur Direktori & Program

### 1. `/soal2_game_guess` (Game "Guess Battle")
Game tebak angka interaktif berbasis teks (*CLI*) multipemain dan batingkat (*multi-level*).
- **Fitur:** Login pemain, penyimpanan akumulasi skor otomatis dalam berkas berbasis JSON (`scores.json`), penanganan eror input (*try-except*), serta pewarnaan terminal interaktif menggunakan pustaka `colorama`.
- **Modul internal:**
  - `main.py`: Titik masuk (*entry point*) utama game.
  - `game.py`: Logika mesin permainan dan penanganan babak level.
  - `scoreboard.py`: Logika I/O baca-tulis berkas papan peringkat (Top 5 pemain terbaik).

### 2. `/soal3_text_analyzer` (Analisis Teks Otomatis)
Program otomasi untuk membaca berkas dokumen mentah teks, memproses data statistik karakter, dan memetakan tren kata kunci dominan.
- **Fitur:** Menghitung total baris, jumlah kata, frekuensi huruf vokal & konsonan, serta memvisualisasikan data frekuensi 5 kata teratas menggunakan grafik batang berbasis ASCII (`#`).
- **Modul internal:**
  - `analyzer.py`: Skrip utama yang mengeksekusi pipeline pemrosesan berkas.
  - `utils.py`: Fungsi pembantu (*helper*) untuk ekstraksi grafik ASCII dan penghitungan karakter alfabetis.

### 3. `/soal4_csv_to_json` (Konversi Data Antar Format)
Program integrasi lintas platform untuk mengolah berkas luaran dari program C (Soal 1).
- **Fitur:** Membaca berkas tabel dinamis `data_mahasiswa.csv`, menyajikannya ke layar secara estetis, menghitung rerata aritmetika seluruh nilai akhir mahasiswa, serta melakukan standardisasi data ke format JSON (`data_mahasiswa.json`).
- **Modul internal:**
  - `convert.py`: Skrip parser data terstruktur (CSV -> JSON).

---

##  Instruksi Pemasangan & Menjalankan Program

### Persyaratan Sistem
- Python versi 3.8 atau yang lebih baru.
- Manajer paket `pip` aktif.