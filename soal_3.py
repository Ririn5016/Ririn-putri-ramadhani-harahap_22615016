# NIM  : 22615016
# Nama : Ririn Putri Ramadhani Harahap
# Soal 3 - Rekap Nilai Praktikum


def rekap_nilai(data):
    total = 0

    print(f"{'Nama':<10}{'Tugas':>10}{'Kuis':>10}{'Akhir':>10}")
    print("-" * 40)

    # Satu loop untuk memproses seluruh tuple
    for nama, tugas, kuis in data:
        akhir = 0.60 * tugas + 0.40 * kuis
        total = total + akhir
        print(f"{nama:<10}{tugas:>10.2f}{kuis:>10.2f}{akhir:>10.2f}")

    rata = total / len(data)
    print("-" * 40)
    print(f"{'Rata-rata nilai akhir kelas':<30}{rata:>10.2f}")


# Data uji
data_uji = {
    "A": [("TINA", 80, 90), ("FARDAN", 75, 85), ("CINTA", 90, 88)],
    "B": [("RINDRA", 100, 90), ("RIRIN", 60, 70), ("ICHA", 85, 75)],
}

for uji, data in data_uji.items():
    print(f"=== Uji {uji} ===")
    rekap_nilai(data)
    print()