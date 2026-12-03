import pandas as pd
from pathlib import Path

# 1. Membaca hasil dari tahap sebelumnya (data perbaikan kota/kabupaten)
df = pd.read_csv(Path("hasil_data_bersih") / "02_wisata_perbaikan_kota.csv",sep=",")

# 2. Menampilkan jumlah missing value setiap kolom
print("\nJumlah missing value setiap kolom:")
print(df.isna().sum())

# 3. Menampilkan data yang deskripsinya kosong
print("\nData dengan deskripsi kosong:")
print(
    df.loc[
        df["deskripsi_bersih"].isna(),
        ["nama_wisata", "kategori", "deskripsi_bersih"]
    ]
)

# 4. Membuat dictionary untuk perbaikan deskripsi
perbaikan_deskripsi = {

    "Taman Safari Indonesia Bogor":
    "Taman Safari Indonesia Bogor merupakan destinasi wisata edukasi dan konservasi satwa. Pengunjung dapat mengamati berbagai jenis satwa dari dekat melalui perjalanan safari serta menikmati fasilitas rekreasi dan edukasi.",

    "Gandaria City Mall":
    "Gandaria City Mall merupakan pusat perbelanjaan di Jakarta Selatan yang menyediakan berbagai toko ritel, restoran, tempat hiburan, dan fasilitas untuk memenuhi kebutuhan pengunjung.",

    "Mall Kelapa Gading":
    "Mall Kelapa Gading merupakan pusat perbelanjaan di Jakarta Utara yang menghadirkan berbagai toko, restoran, fasilitas hiburan, dan pilihan kuliner bagi pengunjung.",

    "Pacific Place Mall":
    "Pacific Place Mall merupakan pusat perbelanjaan di kawasan Sudirman Central Business District, Jakarta Selatan. Tempat ini menyediakan berbagai gerai ritel, restoran, hiburan, dan fasilitas gaya hidup.",

    "Senayan City":
    "Senayan City merupakan pusat perbelanjaan di Jakarta Selatan yang menawarkan berbagai toko, restoran, fasilitas hiburan, serta beragam pilihan kebutuhan dan gaya hidup.",

    "Monumen Mandala":
    "Monumen Mandala merupakan monumen bersejarah di Kota Makassar yang dibangun untuk mengenang perjuangan pembebasan Irian Barat. Monumen ini menjadi salah satu tempat untuk mengenal sejarah perjuangan bangsa Indonesia.",

    "Monumen Pancasila Sakti":
    "Monumen Pancasila Sakti merupakan tempat bersejarah di kawasan Lubang Buaya, Jakarta Timur. Monumen ini dibangun untuk mengenang peristiwa G30S serta para Pahlawan Revolusi.",

    "Museum Dirgantara Mandala":
    "Museum Dirgantara Mandala merupakan museum yang menyimpan berbagai koleksi sejarah perkembangan TNI Angkatan Udara. Koleksinya meliputi pesawat terbang, peralatan penerbangan, dan benda bersejarah kedirgantaraan.",

    "Museum Dirgantara Mandala Yogyakarta":
    "Museum Dirgantara Mandala Yogyakarta merupakan museum kedirgantaraan yang menyajikan sejarah perjuangan dan perkembangan TNI Angkatan Udara melalui koleksi pesawat, persenjataan, serta benda bersejarah.",

    "Museum Fatahillah":
    "Museum Fatahillah atau Museum Sejarah Jakarta merupakan museum yang menyimpan berbagai koleksi sejarah perkembangan Kota Jakarta. Museum ini berada di kawasan Kota Tua dan menempati bangunan bersejarah bekas Balai Kota Batavia.",

    "Museum Satria Mandala":
    "Museum Satria Mandala merupakan museum sejarah perjuangan Tentara Nasional Indonesia yang menyajikan koleksi persenjataan, kendaraan militer, diorama, dan berbagai benda bersejarah kemiliteran.",

    "Museum Tani Jawa Indonesia":
    "Museum Tani Jawa Indonesia merupakan museum yang memperkenalkan sejarah dan perkembangan kehidupan pertanian masyarakat Indonesia. Koleksinya berkaitan dengan peralatan pertanian tradisional dan aktivitas bercocok tanam.",

    "Museum Tekstil":
    "Museum Tekstil merupakan museum yang memperkenalkan sejarah dan perkembangan tekstil Indonesia. Museum ini memiliki koleksi kain tradisional, batik, tenun, serta berbagai peralatan yang berkaitan dengan proses pembuatan tekstil.",

    "Ancol Beach":
    "Ancol Beach merupakan kawasan wisata pantai di Taman Impian Jaya Ancol, Jakarta Utara. Destinasi ini menawarkan suasana tepi laut yang dapat dinikmati untuk bersantai dan berekreasi bersama keluarga.",

    "Pantai Gerupuk":
    "Pantai Gerupuk merupakan destinasi wisata pantai di Lombok Tengah, Nusa Tenggara Barat. Kawasan ini dikenal dengan pemandangan pesisir dan ombak lautnya yang menjadi daya tarik bagi wisatawan, terutama penggemar selancar.",

    "Taman Ismail Marzuki":
    "Taman Ismail Marzuki merupakan pusat kesenian dan kebudayaan di Jakarta Pusat. Kawasan ini menyediakan berbagai fasilitas seni dan budaya, seperti gedung pertunjukan, galeri, perpustakaan, dan planetarium.",

    "Taman Menteng":
    "Taman Menteng merupakan ruang terbuka hijau di Jakarta Pusat yang dapat digunakan masyarakat untuk bersantai, berolahraga, dan melakukan berbagai aktivitas rekreasi di lingkungan perkotaan.",

    "Taman Waduk Pluit":
    "Taman Waduk Pluit merupakan ruang terbuka hijau di Jakarta Utara yang berada di sekitar kawasan Waduk Pluit. Taman ini menyediakan area untuk bersantai, berolahraga, dan menikmati ruang publik.",

    "Dunia Fantasi Ancol":
    "Dunia Fantasi Ancol atau Dufan merupakan taman hiburan di kawasan Taman Impian Jaya Ancol, Jakarta Utara. Destinasi ini menawarkan berbagai wahana permainan dengan beragam tema yang dapat dinikmati oleh pengunjung.",

    "Farmhouse Lembang":
    "Farmhouse Lembang merupakan destinasi wisata rekreasi di Bandung Barat yang menghadirkan suasana bangunan bergaya Eropa. Pengunjung dapat menikmati berbagai spot foto, area rekreasi, dan suasana wisata keluarga.",

    "Taman Impian Jaya Ancol":
    "Taman Impian Jaya Ancol merupakan kawasan wisata terpadu di Jakarta Utara yang menawarkan berbagai pilihan rekreasi, seperti pantai, taman hiburan, wisata edukasi, dan fasilitas hiburan keluarga.",

    "Waterboom Jakarta":
    "Waterboom Jakarta merupakan destinasi wisata air yang menyediakan berbagai wahana permainan air, seperti kolam renang dan seluncuran. Tempat ini menjadi salah satu pilihan rekreasi keluarga.",

    "Pulau Tegal":
    "Pulau Tegal merupakan destinasi wisata bahari di Provinsi Lampung yang menawarkan pemandangan alam pesisir dan laut. Kawasan pulau ini memiliki potensi aktivitas wisata seperti menikmati pantai dan keindahan bawah laut.",

    "Kebun Binatang Ragunan":
    "Kebun Binatang Ragunan merupakan kawasan konservasi dan rekreasi satwa di Jakarta Selatan. Tempat ini menjadi sarana edukasi bagi masyarakat untuk mengenal berbagai jenis satwa dari Indonesia maupun negara lain.",

    "Sea World Ancol":
    "Sea World Ancol merupakan destinasi wisata edukasi yang memperkenalkan kehidupan bawah laut melalui berbagai akuarium dan koleksi biota air. Pengunjung dapat mengenal beragam jenis ikan dan organisme laut.",

    "SeaWorld Ancol":
    "SeaWorld Ancol merupakan destinasi wisata edukasi yang memperkenalkan kehidupan bawah laut melalui berbagai akuarium dan koleksi biota air. Pengunjung dapat mengenal beragam jenis ikan dan organisme laut.",

    "Masjid Al-Markaz":
    "Masjid Al-Markaz Al-Islami merupakan salah satu masjid besar di Kota Makassar, Sulawesi Selatan. Selain berfungsi sebagai tempat ibadah, masjid ini juga menjadi pusat kegiatan keagamaan, pendidikan, dan kegiatan sosial masyarakat."
}

# 5. Mengisi missing value berdasarkan nama destinasi
for nama, deskripsi in perbaikan_deskripsi.items():
    df.loc[
        (df["nama_wisata"] == nama) & (df["deskripsi_bersih"].isna()),
        "deskripsi_bersih"
    ] = deskripsi

# 6. Menampilkan jumlah missing value setelah perbaikan
print("\nJumlah missing value setelah perbaikan:")
print(df["deskripsi_bersih"].isna().sum())

# 7. Menampilkan data yang deskripsinya masih kosong
print("\nData yang deskripsinya masih kosong:")
print(
    df.loc[
        df["deskripsi_bersih"].isna(),
        ["nama_wisata", "kategori", "deskripsi_bersih"]
    ]
)

#8. Cek jumlah missing value setiap kolom setelah perbaikan
print("\nJumlah missing value setiap kolom setelah perbaikan:")
print(df.isna().sum())

# 9. Menyimpan hasil ke file CSV baru
df.to_csv(Path("hasil_data_bersih") / "03_wisata_perbaikan_deskripsi.csv",index=False)
