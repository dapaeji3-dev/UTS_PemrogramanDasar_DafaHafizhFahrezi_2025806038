import csv
import json
import os

def csv_to_json(csv_file, json_file):
    # Validasi apakah file data_mahasiswa.csv buatan program C ada
    if not os.path.exists(csv_file):
        print(f"Error: File '{csv_file}' tidak ditemukan!")
        print("Silakan jalankan program C (Soal 1) terlebih dahulu untuk menghasilkan file CSV.")
        return

    data_mahasiswa = []
    total_nilai_akhir = 0
    jumlah_mahasiswa = 0

    print("\n" + "="*31 + " DATA MAHASISWA (CSV) " + "="*31)
    # Membaca data CSV
    with open(csv_file, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Tampilkan data dengan rapi ke layar
            print(f"Nama: {row['Nama']:<15} | NIM: {row['NIM']:<10} | Nilai Akhir: {row['NilaiAkhir']:<5} | Mutu: {row['Mutu']}")
            
            # Parsing data untuk perhitungan rata-rata dan json
            nilai_akhir = float(row['NilaiAkhir'])
            total_nilai_akhir += nilai_akhir
            jumlah_mahasiswa += 1
            
            # Format objek sesuai kebutuhan contoh di soal UTS
            data_mahasiswa.append({
                "nama": row['Nama'],
                "nim": row['NIM'],
                "nilai_akhir": nilai_akhir,
                "mutu": row['Mutu']
            })
    print("="*86)

    # Menghitung dan menampilkan rata-rata nilai akhir semua mahasiswa
    if jumlah_mahasiswa > 0:
        rata_rata = total_nilai_akhir / jumlah_mahasiswa
        print(f"\nRata-rata Nilai Akhir dari {jumlah_mahasiswa} Mahasiswa: {rata_rata:.2f}")
    
    # Mengonversi dan menulis ke format JSON
    with open(json_file, mode='w', encoding='utf-8') as f:
        json.dump(data_mahasiswa, f, indent=4)
        
    print(f"Berhasil mengonversi data ke format JSON! File disimpan di '{json_file}'.")

if __name__ == "__main__":
    # Merujuk ke file yang dibuat oleh program C di Soal 1
    # Jika file C dijalankan di root, sesuaikan jalurnya.
    csv_to_json("data_mahasiswa.csv", "data_mahasiswa.json")