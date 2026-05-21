def hitung_vokal_konsonan(teks):
    vokal = "aeiouAEIOU"
    konsonan = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
    
    jml_vokal = sum(1 for char in teks if char in vokal)
    jml_konsonan = sum(1 for char in teks if char in konsonan)
    return jml_vokal, jml_konsonan

def buat_grafik_ascii(top_words):
    grafik = ""
    for word, count in top_words:
        # Menampilkan grafik batang vertikal/horizontal menggunakan karakter '#'
        bar = "#" * count
        grafik += f"{word:<12} {bar}\n"
    return grafik