import pandas as pd
from pathlib import Path

# 1. Membaca hasil dari tahap sebelumnya (data perbaikan deskripsi)
df = pd.read_csv(Path("hasil_data_bersih") / "03_wisata_perbaikan_deskripsi.csv",sep=",")

# 2. Menghitung jumlah alamat yang berulang
jumlah_duplikat = df["alamat"].duplicated().sum()

print("\nJumlah alamat duplikat:", jumlah_duplikat)

# 3. Menampilkan seluruh baris dengan alamat yang sama
data_duplikat = df[
    df["alamat"].notna() &
    df["alamat"].duplicated(keep=False)
].sort_values(by="alamat")

print("\nData dengan alamat yang sama:")
print(
    data_duplikat[
        ["nama_wisata", "alamat", "kota_kabupaten", "provinsi"]
    ]
)

# 4. Menyimpan hasil pemeriksaan ke file CSV
data_duplikat.to_csv(Path("data") / "daftar_duplikat_alamat.csv",index=False)

