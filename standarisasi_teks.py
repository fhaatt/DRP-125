import pandas as pd
from pathlib import Path

# 1. Membaca hasil dari tahap sebelumnya (data tanpa duplikat)
df = pd.read_csv(Path("data") / "wisata_indonesia_mentah.csv",sep=",")

# 2. Menampilkan contoh data sebelum standarisasi
print("\nData sebelum standarisasi:")
print(df[["kategori",  "provinsi", "kota_kabupaten"]].head())

# 3. Memilih seluruh kolom yang bertipe teks
kolom_teks = df.select_dtypes(include=["object"]).columns

# 4. Menghapus spasi di awal, akhir dan spasi berlebih menjadi satu spasi pada teks
for kolom in kolom_teks:
    df[kolom] = (
        df[kolom]
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

# 5. Menampilkan contoh data setelah standarisasi
print("\nData setelah standarisasi:")
print(df[["kategori", "kota_kabupaten"]].head())

# 6. Menyimpan hasil ke file CSV baru
df.to_csv(Path("hasil_data_bersih") / "01_wisata_standarisasi_teks.csv",index=False)
