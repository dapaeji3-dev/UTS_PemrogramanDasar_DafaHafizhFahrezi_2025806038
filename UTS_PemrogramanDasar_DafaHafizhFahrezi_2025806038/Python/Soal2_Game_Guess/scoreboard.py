import json
import os

FILE_NAME = "scores.json"

def load_scores():
    if not os.path.exists(FILE_NAME):
        return {}
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return {}

def save_score(name, score):
    scores = load_scores()
    # Jika user sudah ada, akumulasikan skornya
    scores[name] = scores.get(name, 0) + score
    with open(FILE_NAME, "w") as f:
        json.dump(scores, f, indent=4)

def show_top_5():
    scores = load_scores()
    print("\n" + "="*5 + " TOP 5 SCORE " + "="*5)
    # Urutkan berdasarkan skor tertinggi
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:5]
    if not sorted_scores:
        print("Belum ada skor tercatat.")
    for i, (name, pts) in enumerate(sorted_scores, 1):
        print(f"{i}. {name}\n   {pts} pts")
    print("="*23)