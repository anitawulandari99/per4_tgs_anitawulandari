total_hari = int(input("Masukkan jumlah hari proyek: "))

tahun = total_hari // 365
sisa_hari_tahun = total_hari % 365

bulan = sisa_hari_tahun // 30
hari = sisa_hari_tahun % 30

print(f"Hasil konversi: {tahun} tahun, {bulan} bulan, {hari} hari")