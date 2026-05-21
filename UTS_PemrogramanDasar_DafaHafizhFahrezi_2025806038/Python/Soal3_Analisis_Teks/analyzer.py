import os
import re
from utils import hitung_vokal_konsonan, buat_grafik_ascii

def analisis_file(input_filename, output_filename):
    if not os.path.exists(input_filename):
        # Buat file dummy jika file input belum ada agar tidak crash
        with open(input_filename, "w", encoding="utf-8") as f:
            f.write("python program belajar python belajar python\npython sangat seru untuk belajar pemrograman")
            
    with open(input_filename, "r", encoding="utf-8") as f:
        baris_teks = f.readlines()
        
    teks_utuh = "".join(baris_teks)
    
    # Hitung Baris dan Kata
    jumlah_baris = len(baris_teks)
    kata_kata = re.findall(r'\b\w+\b', teks_utuh.lower())
    jumlah_kata = len(kata_kata)
    
    # Hitung Distribusi Kata (Top 5)
    frekuensi_kata = {}
    for kata in kata_kata:
        frekuensi_kata[kata] = frekuensi_kata.get(kata, 0) + 1
        
    top_5_kata = sorted(frekuensi_kata.items(), key=lambda x: x[1], reverse=True)[:5]
    
    # Hitung Vokal & Konsonan
    vokal, konsonan = hitung_vokal_konsonan(teks_utuh)
    
    # Buat string laporan
    laporan = f"=== LAPORAN STATISTIK TEKS ===\n"
    laporan += f"Jumlah Baris             : {jumlah_baris}\n"
    laporan += f"Jumlah Kata              : {jumlah_kata}\n"
    laporan += f"Jumlah Huruf Vokal       : {vokal}\n"
    laporan += f"Jumlah Huruf Konsonan    : {konsonan}\n\n"
    laporan += f"=== GRAFIK FREKUENSI KATA ===\n"
    laporan += buat_grafik_ascii(top_5_kata)
    
    # Simpan ke report.txt
    with open(output_filename, "w", encoding="utf-8") as out:
        out.write(laporan)
        
    print(f"Analisis sukses! Laporan disimpan di '{output_filename}'.")

if __name__ == "__main__":
    analisis_file("input.txt", "report.txt")