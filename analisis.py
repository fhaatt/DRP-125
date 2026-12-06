import pandas as pd
from pathlib import Path

# Membaca dataset bersih
df = pd.read_csv(Path("data") / "wisata_indonesia_final.csv", sep=",")


# A. PEMERIKSAAN DATASET

# 1. Memeriksa ukuran dataset
print("Ukuran Dataset:")
print(df.shape)

# 2. Memeriksa nama kolom
print("\nNama Kolom:")
print(df.columns)

# 3. Memeriksa tipe data
print("\nTipe Data:")
print(df.dtypes)

# 4. Memeriksa data kosong
print("\nData Kosong:")
print(df.isna().sum())

# 5. Memeriksa data duplikat
print("\nData Duplikat:")
print(df.duplicated().sum())
print()


# B. PEMETAAN KOLOM

# 1. Kolom waktu
kolom_waktu = []

# 2. Kolom angka
kolom_angka = ["latitude", "longitude"]

# 3. Kolom kategori
kolom_kategori = ["kategori", "provinsi", "kota_kabupaten"]

# 4. Kolom identitas
kolom_identitas = ["nama_wisata", "nama_lengkap"]


# C. KOLOM TURUNAN

# Membuat kolom status wilayah
df["status_wilayah"] = "Satu Provinsi"

df.loc[ df["provinsi"].str.contains(",", na=False),"status_wilayah"] = "Lintas Provinsi"

# Menampilkan jumlah setiap status wilayah
print("\nJumlah Status Wilayah:")
print(df["status_wilayah"].value_counts())


# D. PERHITUNGAN KPI

# 1. Total destinasi wisata
total_destinasi = df["nama_wisata"].nunique()

# 2. Total kategori wisata
total_kategori = df["kategori"].nunique()

# 3. Total provinsi
provinsi = (
    df["provinsi"].fillna("").str.split(",").explode().str.strip())

provinsi = provinsi[provinsi != ""]
total_provinsi = provinsi.nunique()

# 4. Total kabupaten/kota
total_kabupaten_kota = df["kota_kabupaten"].nunique()

# 5. Rata-rata destinasi per kategori
rata_rata_destinasi = total_destinasi / total_kategori

# Menampilkan KPI
print("\nHASIL KPI")
print("Total Destinasi Wisata:", total_destinasi)
print("Total Kategori Wisata:", total_kategori)
print("Total Provinsi:", total_provinsi)
print("Total Kabupaten/Kota:", total_kabupaten_kota)
print("Rata-rata Destinasi per Kategori:", round(rata_rata_destinasi, 2))


# E. PENGELOMPOKAN (GROUPING)

# Menghitung jumlah destinasi berdasarkan kategori
per_kategori = (
    df.groupby("kategori")
    .agg(
        jumlah_destinasi=("nama_wisata", "nunique")
    )
.reset_index())

# Mengurutkan dari jumlah terbanyak
per_kategori = per_kategori.sort_values(
    by="jumlah_destinasi",
    ascending=False
)

# Menghitung persentase setiap kategori
per_kategori["persentase"] = (
    per_kategori["jumlah_destinasi"]
    / per_kategori["jumlah_destinasi"].sum()
    * 100
)

print("\nJUMLAH DESTINASI PER KATEGORI")
print(per_kategori)


# F. ANALISIS PERINGKAT 

# 1. Menghitung jumlah destinasi per provinsi
data_provinsi = df[["nama_wisata", "provinsi"]].copy()

data_provinsi["provinsi"] = (
    data_provinsi["provinsi"]
    .fillna("")
    .str.split(",")
)

data_provinsi = data_provinsi.explode("provinsi")
data_provinsi["provinsi"] = data_provinsi["provinsi"].str.strip()

data_provinsi = data_provinsi[
    data_provinsi["provinsi"] != ""
]


per_provinsi = (
    data_provinsi.groupby("provinsi")
    .agg(
        jumlah_destinasi=("nama_wisata", "nunique")
    )
    .reset_index()
    .sort_values(
        by="jumlah_destinasi",
        ascending=False
    )
)

# 2. Mengambil 10 provinsi dengan destinasi terbanyak
top_10_provinsi = per_provinsi.head(10)

# 3. Menentukan kategori dengan destinasi terbanyak
kategori_tertinggi = per_kategori.head(1)

# 4. Menentukan provinsi dengan destinasi terbanyak
provinsi_tertinggi = per_provinsi.head(1)

print("\nTOP 10 PROVINSI")
print(top_10_provinsi)

print("\nKATEGORI DENGAN DESTINASI TERBANYAK")
print(kategori_tertinggi)

print("\nPROVINSI DENGAN DESTINASI TERBANYAK")
print(provinsi_tertinggi)


# Menyimpan hasil ke CSV
per_kategori.to_csv(Path("hasil_analisis") / "per_kategori.csv",index=False)

per_provinsi.to_csv(Path("hasil_analisis") / "per_provinsi.csv",index=False)

top_10_provinsi.to_csv(Path("hasil_analisis") / "top_10_provinsi.csv",index=False)