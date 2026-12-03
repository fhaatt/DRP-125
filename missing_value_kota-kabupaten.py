import pandas as pd
from pathlib import Path

# 1. Membaca hasil dari tahap sebelumnya (data standarisasi teks)
df = pd.read_csv(Path("hasil_data_bersih") / "01_wisata_standarisasi_teks.csv",sep=",")

# 2. Menampilkan jumlah missing value setiap kolom
print("\nJumlah missing value setiap kolom:")
print(df.isna().sum())

# 3. Menampilkan data yang kota/kabupatennya kosong
print("\nData dengan kota/kabupaten kosong:")
print(df.loc[df["kota_kabupaten"].isna(),["nama_wisata", "provinsi", "kota_kabupaten"]])

# 4. Membuat dictionary untuk perbaikan lokasi
perbaikan_lokasi = {
    "Bukit Selong": "Lombok Timur",
    "Bukit Selong Lombok Timur": "Lombok Timur",
    "Gunung Rinjani": "Lombok Timur, Lombok Utara, Lombok Tengah, Lombok Barat",
    "Gunung Tambora": "Bima, Dompu",
    "Pantai Cemara": "Lombok Timur",
    "Pantai Pink": "Lombok Timur",
    "Gili Petelu": "Lombok Timur",
    "Gili Sulat": "Lombok Timur",
    "Pulau Gili Banta": "Bima",
    "Pulau Moyo": "Sumbawa",
    "Pulau Satonda": "Dompu",
    "Taman Nasional Gunung Rinjani": "Lombok Timur, Lombok Utara, Lombok Tengah, Lombok Barat",
    "Taman Nasional Gunung Tambora": "Bima, Dompu",
    "Taman Nasional Laut Sawu": "Kupang, Timor Tengah Selatan, Rote Ndao, Sabu Raijua, Sumba Timur, Sumba Tengah, Sumba Barat, Sumba Barat Daya, Manggarai, Manggarai Barat",
    "Taman Nasional Tambora": "Dompu, Bima",
    "Pulau Flores": "Manggarai Barat, Manggarai, Manggarai Timur, Ngada, Nagekeo, Ende, Sikka, Flores Timur",
    "Pulau Lombok Timur": "Kota Mataram, Lombok Barat, Lombok Tengah, Lombok Timur, Lombok Utara",
    "Pulau Sumbawa Besar": "Sumbawa Barat, Sumbawa, Dompu, Bima, Kota Bima"
}

# 5. Mengisi missing value berdasarkan nama destinasi
for nama, lokasi in perbaikan_lokasi.items():
    df.loc[
        (df["nama_wisata"] == nama) & (df["kota_kabupaten"].isna()),
        "kota_kabupaten"
    ] = lokasi

# 6. Menampilkan jumlah missing value setelah perbaikan
print("\nJumlah missing value setelah perbaikan:")
print(df["kota_kabupaten"].isna().sum())

# 7. Menampilkan data yang masih memiliki missing value
print("\nData yang kota/kabupatennya masih kosong:")
print(df.loc[df["kota_kabupaten"].isna(),["nama_wisata", "provinsi", "kota_kabupaten"]])

#8. Cek jumlah missing value setiap kolom setelah perbaikan
print("\nJumlah missing value setiap kolom setelah perbaikan:")
print(df.isna().sum())

# 9. Menyimpan hasil ke file CSV baru
df.to_csv(Path("hasil_data_bersih") / "02_wisata_perbaikan_kota.csv",index=False)
