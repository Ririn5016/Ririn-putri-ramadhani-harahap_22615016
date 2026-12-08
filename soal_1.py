# NIM  : 22615016
# Nama : Ririn Putri Ramadhani Harahap
# Soal 1 - Kartu Peserta Praktikum


def buat_kartu(nama, nim, kelas):
    # Validasi: NIM minimal 3 karakter dan tanpa spasi
    if len(nim) < 3 or " " in nim:
        print("NIM tidak valid (minimal 3 karakter dan tanpa spasi)")
        return

    # Bersihkan data
    nama = nama.strip().title()
    kelas = kelas.strip().upper()

    # Bentuk kode peserta
    kode = kelas + "-" + nim[-3:]

    # Tampilkan dengan label sejajar
    print(f"{'Nama':<8}: {nama}")
    print(f"{'NIM':<8}: {nim}")
    print(f"{'Kelas':<8}: {kelas}")
    print(f"{'Kode':<8}: {kode}")


# Data uji
data_uji = {
    "A": (" RIRIN ", "22615016", " sti-a "),
    "B": (" FARDAN ", "22615063", " sti-b "),
}

for uji, (nama, nim, kelas) in data_uji.items():
    print(f"=== Uji {uji} ===")
    buat_kartu(nama, nim, kelas)
    print()