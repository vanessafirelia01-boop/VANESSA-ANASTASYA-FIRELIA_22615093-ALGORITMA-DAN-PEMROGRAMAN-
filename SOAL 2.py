# NIM  : (22615093)
# Nama : (Vanessa Anastasya Firelia)
# Soal 2 - Nota Pembelian Paket Praktikum

# Masukan data
nama_paket = input("Nama paket       : ")
harga_paket = float(input("Harga paket      : "))   # tidak negatif
jumlah = int(input("Jumlah pembelian : "))          # harus positif

# Simpan nama dan harga dalam tuple
produk = (nama_paket, harga_paket)
nama, harga = produk

# Hitung subtotal
subtotal = harga * jumlah

# Diskon 10% jika subtotal minimal Rp150.000
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

# Tampilkan nota: teks rata kiri, angka rata kanan, nominal 2 desimal
print()
print("=" * 32)
print("        NOTA PEMBELIAN")
print("=" * 32)
print(f"{'Nama Paket':<12}: {nama:<18}")
print(f"{'Jumlah':<12}: {jumlah:>18}")
print(f"{'Harga':<12}: {harga:>18,.2f}")
print(f"{'Subtotal':<12}: {subtotal:>18,.2f}")
print(f"{'Diskon':<12}: {diskon:>18,.2f}")
print("-" * 32)
print(f"{'Bayar':<12}: {bayar:>18,.2f}")