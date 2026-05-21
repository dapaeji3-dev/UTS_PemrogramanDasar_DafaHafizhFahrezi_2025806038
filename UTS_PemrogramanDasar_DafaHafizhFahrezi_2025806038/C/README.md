Berikut adalah dokumen **`README.md`** yang lengkap, terstruktur, dan mendalam untuk masing-masing folder `/C` dan `/Python` guna melengkapi berkas *repository* GitHub UTS kamu. Dokumen ini ditulis menggunakan format Markdown resmi dengan penjelasan alur eksekusi program.

---

### Berkas 1: Untuk Folder `/C/README.md`
[file-tag: code-generated-file-1-1779357639664784194]

```markdown
# Soal 1: Sistem Data Mahasiswa Terintegrasi (Bahasa C)

Dokumentasi untuk program manajemen data mahasiswa berbasis *Command Line Interface* (CLI) menggunakan konsep alokasi memori dinamis (*Linked List*).

## 📌 Deskripsi Program
Program ini dirancang untuk mengelola data nilai mahasiswa (Tugas, UTS, dan UAS), menghitung nilai akhir secara otomatis berdasarkan bobot persentase tertentu, menentukan huruf mutu, serta menyimpan dan memanipulasi data langsung ke dalam memori maupun file eksternal.

### Komponen Nilai & Bobot:
- **Nilai Tugas:** 30%
- **Nilai UTS:** 30%
- **Nilai UAS:** 40%

### Standar Huruf Mutu:
- **A**: Nilai Akhir $\ge$ 85
- **B**: Nilai Akhir $\ge$ 70
- **C**: Nilai Akhir $\ge$ 55
- **D**: Nilai Akhir $\ge$ 40
- **E**: Nilai Akhir $<$ 40

---

##  Fitur Utama
1. **Tambah Data Mahasiswa:** Memasukkan Nama, NIM, serta komponen nilai ke dalam struktur *Linked List* dinamis.
2. **Tampilkan Tabel Nilai:** Menyajikan seluruh data yang tersimpan ke layar terminal dalam bentuk tabel yang rapi.
3. **Cari Mahasiswa:** Melakukan pencarian data spesifik berdasarkan nomor induk (NIM).
4. **Hapus Mahasiswa:** Menghapus record mahasiswa berdasarkan NIM dan melakukan manajemen memori dengan membebaskan alokasi pointer menggunakan fungsi `free()`.
5. **Ekspor ke CSV:** Menyimpan seluruh data mahasiswa yang aktif di linked list ke dalam file terstruktur `data_mahasiswa.csv`.

---

##  Instruksi Menjalankan Program

### Persyaratan Sistem
- Kompilator C (seperti `gcc` atau `clang`) harus sudah terpasang pada perangkat Anda.

### Langkah-Langkah Eksekusi
1. Buka terminal atau command prompt, lalu arahkan (*change directory*) ke dalam folder ini:
   ```bash
   cd C