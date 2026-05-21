import random
from colorama import Fore, Style, init
from scoreboard import save_score

# Inisialisasi colorama
init(autoreset=True)

def play_level(level_num, max_range, max_attempts):
    print(f"\n--- {Fore.CYAN}LEVEL {level_num}{Style.RESET_ALL} (Angka 1-{max_range}) ---")
    secret_number = random.randint(1, max_range)
    
    for attempt in range(1, max_attempts + 1):
        try:
            tebakan = int(input(f"Percobaan {attempt}/{max_attempts} - Masukkan tebakan: "))
            if tebakan < 1 or tebakan > max_range:
                print(f"{Fore.YELLOW}Tebakan harus di antara 1 dan {max_range}!")
                continue
            
            if tebakan == secret_number:
                attempts_left = max_attempts - attempt
                score_won = (attempts_left + 1) * 10
                print(f"{Fore.GREEN}Selamat! Tebakan Anda BENAR. Anda mendapatkan {score_won} pts.")
                return score_won
            elif tebakan < secret_number:
                print(f"{Fore.RED}Terlalu KECIL!")
            else:
                print(f"{Fore.RED}Terlalu BESAR!")
        except ValueError:
            print(f"{Fore.YELLOW}Input tidak valid! Masukkan angka saja.")
            
    print(f"{Fore.RED}Kesempatan habis! Angka yang benar adalah: {secret_number}")
    return 0

def start_game(player_name):
    print(f"\nHalo {Fore.BLUE}{player_name}{Style.RESET_ALL}, selamat datang di Guess Battle!")
    
    # Simpan total poin game sesi ini
    total_score = 0
    
    # Level 1
    score = play_level(1, 10, 3)
    total_score += score
    
    # Lanjut Level 2 jika menang atau mau lanjut terus
    if score > 0:
        score = play_level(2, 50, 5)
        total_score += score
    
    # Lanjut Level 3
    if score > 0:
        score = play_level(3, 100, 7)
        total_score += score

    if total_score > 0:
        save_score(player_name, total_score)
        print(f"\n{Fore.GREEN}Total skor baru Anda disimpan: {total_score} pts!")
    else:
        print("\nJangan menyerah, coba lagi di turnamen berikutnya!")