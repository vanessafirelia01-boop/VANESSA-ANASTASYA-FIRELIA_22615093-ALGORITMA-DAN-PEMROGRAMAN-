# NIM  : (22615093}
# Nama : (Vanessa Anastasya Firelia)
# Soal 4 - Antrean Konsultasi Mahasiswa

# Data uji A
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"
# Data uji B (hapus tanda # di bawah untuk mengujinya)
# antrean = ["Fani", "Gilang", "Hana"]
# nama_baru = "Indra"
# nama_prioritas = "Joko"

# Tambahkan nama baru di belakang antrean
antrean.append(nama_baru)

# Sisipkan nama prioritas di depan antrean
antrean.insert(0, nama_prioritas)

# Layani dan keluarkan orang pertama
dilayani = antrean.pop(0)

# Tampilkan hasil
print(f"{'Dilayani':<20}: {dilayani}")
print(f"{'Sisa antrean':<20}: {antrean}")
print(f"{'Jumlah tersisa':<20}: {len(antrean)} orang")
print(f"{'Dua nama terdepan':<20}: {antrean[:2]}")