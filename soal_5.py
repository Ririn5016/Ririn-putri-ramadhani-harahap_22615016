# NIM  : 22615016
# Nama : Ririn putri Ramadhani Harahap
# Soal 5 - Arsip Peserta Praktikum

NAMA_FILE = "peserta_praktikum.txt"


def arsip_peserta(peserta_awal, peserta_baru):
    # Susun teks awal: satu nama per baris, termasuk newline setelah nama terakhir
    teks_awal = "\n".join(peserta_awal) + "\n"

    # Tulis dengan mode 'w' (mulai ulang file)
    with open(NAMA_FILE, "w", encoding="utf-8") as f:
        f.write(teks_awal)

    # Tambahkan satu nama dengan mode 'a'
    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(peserta_baru + "\n")

    # Baca seluruh isi dengan mode 'r'
    with open(NAMA_FILE, "r", encoding="utf-8") as f:
        isi = f.read()

    print(isi, end="")


# Data uji
data_uji = {
    "A": (["FARDAN", "TINA", "CiNTA"], "RINDRA"),
    "B": (["ICHA", "FIRA", "RIKA"], "LANA"),
}

for uji, (awal, baru) in data_uji.items():
    print(f"=== Uji {uji} ===")
    arsip_peserta(awal, baru)
    print()