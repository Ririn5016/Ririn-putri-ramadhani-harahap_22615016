# NIM  : 22615016
# Nama : Ririn Putri Ramadhani Harahap
# Soal 4 - Antrean Konsultasi Mahasiswa


def kelola_antrean(antrean, nama_baru, nama_prioritas):
    antrean.append(nama_baru)            # tambah di belakang
    antrean.insert(0, nama_prioritas)    # sisipkan di depan
    dilayani = antrean.pop(0)            # layani orang pertama

    print(f"Dilayani        : {dilayani}")
    print(f"Sisa antrean    : {antrean}")
    print(f"Jumlah tersisa  : {len(antrean)}")
    print(f"Dua nama depan  : {antrean[:2]}")


# Data uji
data_uji = {
    "A": (["FARDAN", "CINTA", "TINA"], "RINDRA", "ICHA"),
    "B": (["RIKO", "LANA", "ADAN"], "FIRA", "PUTRI"),
}

for uji, (antrean, nama_baru, nama_prioritas) in data_uji.items():
    print(f"=== Uji {uji} ===")
    kelola_antrean(antrean, nama_baru, nama_prioritas)
    print()