from game import start_game
from scoreboard import show_top_5

def main():
    print("=== TURNAMEN GUESS BATTLE CLI ===")
    nama = input("Masukkan Nama/Login Anda: ").strip()
    if not nama:
        nama = "Player_Guest"
        
    start_game(nama)
    show_top_5()

if __name__ == "__main__":
    main()