# NIM  : (22615093)
# Nama : (Vanessa Anastasya Firelia)
# Soal 1 - Kartu Peserta Praktikum

# Masukan data (NIM tetap string agar angka 0 di depan tidak hilang)
nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")      # minimal 3 karakter, tanpa spasi
kelas = input("Masukkan kelas : ")

# Bersihkan dan rapikan teks
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Kode peserta = kelas + "-" + 3 karakter terakhir NIM
kode = kelas + "-" + nim[-3:]

# Tampilkan kartu dengan label sejajar
print()
print("=== KARTU PESERTA PRAKTIKUM ===")
print(f"{'Nama':<13}: {nama}")
print(f"{'NIM':<13}: {nim}")
print(f"{'Kelas':<13}: {kelas}")
print(f"{'Kode Peserta':<13}: {kode}")