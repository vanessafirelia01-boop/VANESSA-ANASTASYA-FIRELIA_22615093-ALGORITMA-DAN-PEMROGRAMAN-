# NIM  : (22615093)
# Nama : (Vanessa Anastasya Firelia)
# Soal 5 - Arsip Peserta Praktikum

# Data uji A
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"
# Data uji B (hapus tanda # di bawah untuk mengujinya)
# peserta_awal = ["Eko", "Fani", "Gilang"]
# peserta_baru = "Hana"

nama_file = "peserta_praktikum.txt"

# Susun teks awal: satu nama per baris, termasuk newline terakhir
teks_awal = "\n".join(peserta_awal) + "\n"

# Mode w: tulis tiga nama awal (isi lama ditimpa)
with open(nama_file, "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Mode a: tambahkan satu nama di akhir file
with open(nama_file, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Mode r: baca seluruh isi file
with open(nama_file, "r", encoding="utf-8") as file:
    isi = file.read()

print("Isi file peserta_praktikum.txt:")
print(isi, end="")