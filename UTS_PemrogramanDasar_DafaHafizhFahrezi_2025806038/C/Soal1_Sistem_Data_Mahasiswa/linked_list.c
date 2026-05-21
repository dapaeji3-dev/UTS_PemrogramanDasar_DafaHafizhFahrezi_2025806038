#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct Mahasiswa {
    char nama[50];
    char nim[20];
    float tugas;
    float uts;
    float uas;
    float nilai_akhir;
    char mutu;
    struct Mahasiswa* next;
} Mahasiswa;

void hitungNilai(Mahasiswa* m) {
    m->nilai_akhir = (0.3 * m->tugas) + (0.3 * m->uts) + (0.4 * m->uas);
    if (m->nilai_akhir >= 85) m->mutu = 'A';
    else if (m->nilai_akhir >= 70) m->mutu = 'B';
    else if (m->nilai_akhir >= 55) m->mutu = 'C';
    else if (m->nilai_akhir >= 40) m->mutu = 'D';
    else m->mutu = 'E';
}

void tambahMahasiswa(Mahasiswa** head) {
    Mahasiswa* baru = (Mahasiswa*)malloc(sizeof(Mahasiswa));
    if (!baru) {
        printf("Gagal alokasi memori!\n");
        return;
    }
    
    printf("\n--- Input Data Mahasiswa ---\n");
    printf("Nama: "); scanf(" %[^\n]", baru->nama);
    printf("NIM : "); scanf("%s", baru->nim);
    printf("Nilai Tugas: "); scanf("%f", &baru->tugas);
    printf("Nilai UTS  : "); scanf("%f", &baru->uts);
    printf("Nilai UAS  : "); scanf("%f", &baru->uas);
    
    hitungNilai(baru);
    baru->next = *head;
    *head = baru;
    printf("Data berhasil ditambahkan!\n");
}

void tampilkanTabel(Mahasiswa* head) {
    if (!head) {
        printf("\n[ Data Kosong ]\n");
        return;
    }
    printf("\n====================================================================\n");
    printf("| %-20s | %-10s | %-5s | %-5s | %-5s | %-6s | %-4s |\n", "Nama", "NIM", "Tugas", "UTS", "UAS", "Akhir", "Mutu");
    printf("====================================================================\n");
    Mahasiswa* curr = head;
    while (curr) {
        printf("| %-20s | %-10s | %-5.1f | %-5.1f | %-5.1f | %-6.1f | %-4c |\n",
               curr->nama, curr->nim, curr->tugas, curr->uts, curr->uas, curr->nilai_akhir, curr->mutu);
        curr = curr->next;
    }
    printf("====================================================================\n");
}

void cariMahasiswa(Mahasiswa* head) {
    char target[20];
    printf("\nMasukkan NIM yang dicari: "); scanf("%s", target);
    
    Mahasiswa* curr = head;
    while (curr) {
        if (strcmp(curr->nim, target) == 0) {
            printf("\nData Ditemukan:\nNama: %s\nNIM: %s\nNilai Akhir: %.2f (Mutu: %c)\n", 
                   curr->nama, curr->nim, curr->nilai_akhir, curr->mutu);
            return;
        }
        curr = curr->next;
    }
    printf("Mahasiswa dengan NIM %s tidak ditemukan.\n", target);
}

void hapusMahasiswa(Mahasiswa** head) {
    char target[20];
    printf("\nMasukkan NIM yang akan dihapus: "); scanf("%s", target);
    
    Mahasiswa *curr = *head, *prev = NULL;
    while (curr) {
        if (strcmp(curr->nim, target) == 0) {
            if (!prev) *head = curr->next;
            else prev->next = curr->next;
            
            free(curr); // Free memori sesuai tantangan soal
            printf("Data NIM %s berhasil dihapus dan memori dibebaskan!\n", target);
            return;
        }
        prev = curr;
        curr = curr->next;
    }
    printf("NIM %s tidak ditemukan.\n", target);
}

void simpanKeCSV(Mahasiswa* head) {
    FILE* file = fopen("data_mahasiswa.csv", "w");
    if (!file) {
        printf("Gagal membuka file csv!\n");
        return;
    }
    
    fprintf(file, "Nama,NIM,Tugas,UTS,UAS,NilaiAkhir,Mutu\n");
    Mahasiswa* curr = head;
    while (curr) {
        fprintf(file, "%s,%s,%.1f,%.1f,%.1f,%.1f,%c\n",
                curr->nama, curr->nim, curr->tugas, curr->uts, curr->uas, curr->nilai_akhir, curr->mutu);
        curr = curr->next;
    }
    fclose(file);
    printf("Seluruh data berhasil disimpan ke 'data_mahasiswa.csv'!\n");
}

int main() {
    Mahasiswa* head = NULL;
    int pilihan;
    
    do {
        printf("\n=== MENU MANAJEMEN MAHASISWA ===\n");
        printf("1. Tambah Data Mahasiswa\n");
        printf("2. Tampilkan Tabel Nilai\n");
        printf("3. Cari Mahasiswa (NIM)\n");
        printf("4. Hapus Mahasiswa (NIM)\n");
        printf("5. Simpan ke data_mahasiswa.csv\n");
        printf("6. Keluar\n");
        printf("Pilihan: "); scanf("%d", &pilihan);
        
        switch (pilihan) {
            case 1: tambahMahasiswa(&head); break;
            case 2: tampilkanTabel(head); break;
            case 3: cariMahasiswa(head); break;
            case 4: hapusMahasiswa(&head); break;
            case 5: simpanKeCSV(head); break;
            case 6: printf("Keluar... Membebaskan sisa memori.\n"); break;
            default: printf("Pilihan tidak valid!\n");
        }
    } while (pilihan != 6);
    
    while (head) {
        Mahasiswa* temp = head;
        head = head->next;
        free(temp);
    }
    return 0;
}