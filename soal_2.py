# NIM  : 22615016
# Nama : Ririn Putri Ramadhani Harahap
# Soal 2 - Nota Pembelian Paket Praktikum


def cetak_nota(produk, jumlah):
    nama, harga = produk  # tuple produk (nama, harga)

    # Validasi: harga tidak negatif, jumlah positif
    if harga < 0 or jumlah <= 0:
        print("Data tidak valid (harga tidak boleh negatif, jumlah harus positif)")
        return

    subtotal = harga * jumlah

    # Satu if-else untuk diskon
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    print(f"{'Nama Paket':<12}: {nama}")
    print(f"{'Jumlah':<12}: {jumlah:>15d}")
    print(f"{'Harga':<12}: Rp{harga:>15,.2f}")
    print(f"{'Subtotal':<12}: Rp{subtotal:>15,.2f}")
    print(f"{'Diskon':<12}: Rp{diskon:>15,.2f}")
    print(f"{'Bayar':<12}: Rp{bayar:>15,.2f}")


# Data uji
data_uji = {
    "A": (("Paket Kabel", 25000), 5),
    "B": (("Paket Kabel", 25000), 6),
    "C": (("Paket Sensor", 37500.50), 4),
}

for uji, (produk, jumlah) in data_uji.items():
    print(f"=== Uji {uji} ===")
    cetak_nota(produk, jumlah)
    print()