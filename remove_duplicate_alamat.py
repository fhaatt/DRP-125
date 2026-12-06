import pandas as pd
from pathlib import Path

# 1. Membaca data hasil tahap 03B
df = pd.read_csv(
    Path("hasil_data_bersih") / "03_wisata_perbaikan_deskripsi.csv"
)

# 2. Menentukan nama destinasi yang akan dihapus
nama_dihapus = [
    "Trans Studio Mall",
    "Pulau Berau",
    "Puri Saren Agung",
    "Taman Nasional Halmahera",
    "Bukit Barisan",
    "Bukit Barisan Selatan",
    "Taman Laut Banda",
    "Pasar Mamuju",
    "Museum Angkut Batu",
    "Museum Bahari Jakarta",
    "Museum Dirgantara Mandala Yogyakarta",
    "Museum Keraton Surakarta",
    "Museum Keris",
    "Museum Mulawarman Tenggarong",
    "Museum Negeri Mataram",
    "Museum NTB",
    "Museum Puri Lukisan Bali",
    "Museum Prasasti Jakarta",
    "Museum Prasasti",
    "Museum Kalimantan Tengah",
    "Museum Palangka Raya",
    "Museum Nusa Tenggara Barat",
    "Museum Sulawesi Barat",
    "Pantai Mutun Lampung",
    "Pacific Place Jakarta",
    "Pantai Ternate",
    "Pasar Santa Jakarta",
    "Benteng Kuto Besak Palembang",
    "Pahawang Island",
    "Pura Besakih Bali",
    "Pura Uluwatu",
    "Goa Lawah",
    "Pura Taman Ayun Bali",
    "Taman Ayun",
    "Pura Ulun Danu Beratan Bali",
    "Pura Tanah Lot Bali",
    "Sindu Kusuma Edupark Jogja",
    "Ancol Dreamland",
    "Taman Mini Indonesia Indah Jakarta",
    "Taman Nasional Bantimurung",
    "Gunung Ciremai",
    "Gunung Gede Pangrango",
    "Gunung Halimun Salak National Park",
    "Gunung Palung National Park",
    "Taman Nasional Tambora",
    "Way Kambas National Park",
    "Tebing Breksi Yogyakarta",
    "Alun-Alun Magelang",
    "Alun-Alun Malang",
    "Alun-Alun Utara Yogyakarta",
    "Alun-Alun Solo",
    "Benteng Speelwijk Banten",
    "Bukit Bintang",
    "Bukit Holbung",
    "Bukit Klangon",
    "Bukit Kuneer",
    "Bukit Rhema Magelang",
    "Bukit Selong Lombok Timur",
    "Dago Dreampark",
    "Dunia Fantasi",
    "Dusun Semilir Semarang",
    "Eco Green Park Batu",
    "Discovery Shopping Mall Bali",
    "Grand Indonesia Shopping Town",
    "Grand Indonesia",
    "Gunung Ternate",
    "Benteng Buton Baubau",
    "Kebun Binatang Medan Zoo",
    "Medan Zoo",
    "Masjid Istiqlal Jakarta",
    "Bukit Asah Karangasem",
    "Bukit Jempol",
    "Mall Plaza Balikpapan",
    "Plaza Balikpapan",
    "Mall Tanjung Bunga",
    "Mall Sulteng",
    "Museum Keramik",
    "Pantai Mandalika",
    "Kebun Raya Malang",
    "Benteng Baluwarti"
]

# 3. Menghapus nama destinasi yang terdapat dalam daftar
print("Jumlah data sebelum penghapusan:", len(df))

df = df[~df["nama_wisata"].isin(nama_dihapus)]

print("Jumlah data setelah penghapusan:", len(df))
print("Jumlah data yang dihapus:", len(nama_dihapus))

# 2. Menghitung jumlah alamat yang berulang
jumlah_duplikat = df["alamat"].duplicated().sum()

print("\nJumlah alamat duplikat:", jumlah_duplikat)

# 4. Menyimpan hasil penghapusan
df.to_csv(
    Path("hasil_data_bersih") / "04_wisata_tanpa_duplikat.csv",
    index=False
)
