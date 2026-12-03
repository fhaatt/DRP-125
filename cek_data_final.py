import pandas as pd
from pathlib import Path

df = pd.read_csv(Path("data") / "wisata_indonesia_final.csv", sep=",")

# cek ukuran dan struktur dataset
print("=" * 45)
print("DATASET WISATA INDONESIA")
print("=" * 45)

print("\nUkuran dataset :", df.shape)

print(df.head())


# cek kesehatan data
print("\n" + "=" * 45)
print("INFORMASI DATASET")
print("=" * 45)

df.info()

print("\nJumlah missing values:")
print(df.isna().sum())


# cek duplicate
print("\n" + "=" * 45)
print("DUPLICATE DATA")
print("=" * 45)

print("Jumlah data duplikat =", df.duplicated().sum())


# cek konsistensi penulisan
print("\n" + "=" * 45)
print("KONSISTENSI PENULISAN")
print("=" * 45)

df["kategori"] = df["kategori"].str.strip().str.replace(r"\s+", " ", regex=True)
print()
print(df["kategori"].value_counts())

print()
print(df["nama_wisata"].value_counts())

print()
print(df["provinsi"].value_counts())

df["kota_kabupaten"] = df["kota_kabupaten"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()
print()
print(df["kota_kabupaten"].value_counts())


# cek alamat dan nama lengkap
print("\n" + "=" * 45)
print("PEMERIKSAAN ALAMAT DAN NAMA LENGKAP")
print("=" * 45)

print("\nAlamat:")
print("Jumlah alamat unik =", df["alamat"].nunique())
print("Jumlah alamat berulang =", df["alamat"].duplicated().sum())

print("\nNama lengkap:")
print("Jumlah nama unik =", df["nama_lengkap"].nunique())
print("Jumlah nama berulang =", df["nama_lengkap"].duplicated().sum())


# cek spasi berlebih
kolom_teks = [
    "kategori",
    "nama_wisata",
    "provinsi",
    "kota_kabupaten",
    "alamat",
    "nama_lengkap"
]

print("\nPemeriksaan spasi berlebih:")

for kolom in kolom_teks:
    spasi = (
        df[kolom].notna() 
            & (
            df[kolom].ne(df[kolom].str.strip())
            | df[kolom].str.contains(r"\s{2,}", na=False)
        )
    ).sum()

    print(f"{kolom} =", spasi)


# cek validitas koordinat
print("\n" + "=" * 45)
print("PEMERIKSAAN VALIDITAS KOORDINAT")
print("=" * 45)

print("\nRentang Latitude:")
print("Minimum =", df["latitude"].min())
print("Maksimum =", df["latitude"].max())

print("\nRentang Longitude:")
print("Minimum =", df["longitude"].min())
print("Maksimum =", df["longitude"].max())

latitude_invalid = df[
    (df["latitude"] < -90) | (df["latitude"] > 90)
]

longitude_invalid = df[
    (df["longitude"] < -180) | (df["longitude"] > 180)
]

print("\nJumlah latitude tidak valid =", len(latitude_invalid))
print("Jumlah longitude tidak valid =", len(longitude_invalid))


# cek koordinat di luar perkiraan wilayah Indonesia
print("\n" + "=" * 45)
print("PEMERIKSAAN WILAYAH INDONESIA")
print("=" * 45)

koordinat_luar = df[
    (df["latitude"] < -11) |
    (df["latitude"] > 6) |
    (df["longitude"] < 95) |
    (df["longitude"] > 141)
]

print("Jumlah koordinat di luar perkiraan wilayah Indonesia =", len(koordinat_luar))
print()