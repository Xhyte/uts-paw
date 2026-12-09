from sqlalchemy.orm import Session
from app.database import engine
from app.models import Item, Kategori

data_awal = [
    {"judul": "Unfinished Goodbye", "kategori": "Novel", "penulis": "Syahid Muhammad", "tahunTerbit": 2024, "status": "Sedang dibaca"},
    {"judul": "Bumi", "kategori": "Novel", "penulis": "Tere Liye", "tahunTerbit": 2014, "status": "Dimiliki"},
    {"judul": "Bulan", "kategori": "Novel", "penulis": "Tere Liye", "tahunTerbit": 2015, "status": "Dimiliki"},
    {"judul": "The Alchemist", "kategori": "Novel", "penulis": "Paulo Coelho", "tahunTerbit": 1988, "status": "Dimiliki"},
    {"judul": "Why? World War I & II Shook Up The World", "kategori": "Komik", "penulis": "Grimnamu", "tahunTerbit": 2013, "status": "Dimiliki"},
    {"judul": "Matahari", "kategori": "Novel", "penulis": "Tere Liye", "tahunTerbit": 2016, "status": "Dimiliki"},
    {"judul": "RPAL (Rangkuman Pengetahuan Alam Lengkap)", "kategori": "Pengetahuan", "penulis": "Tim Redaksi Pustaka Baru Press", "tahunTerbit": 2015, "status": "Dimiliki"},
    {"judul": "Pintar RPUL Global Indonesia & Dunia", "kategori": "Pengetahuan", "penulis": "Ahmad Purwanto, S.Pd", "tahunTerbit": 2016, "status": "Dimiliki"},
    {"judul": "Daun Yang Jatuh Tak Pernah Membenci Angin", "kategori": "Novel", "penulis": "Tere Liye", "tahunTerbit": 2010, "status": "Dimiliki"},
    {"judul": "Naruto", "kategori": "Komik", "penulis": "Masashi Kishimoto", "tahunTerbit": 1999, "status": "Dimiliki"},
]

with Session(engine) as db:
    map_kat = {}
    for nama_kat in ["Novel", "Komik", "Pengetahuan"]:
        kat = Kategori(nama=nama_kat)
        db.add(kat)
        db.flush()
        map_kat[nama_kat] = kat.id

    for d in data_awal:
        db.add(Item(
            judul=d["judul"],
            penulis=d["penulis"],
            tahun_terbit=d["tahunTerbit"],
            status=d["status"],
            kategori_id=map_kat[d["kategori"]],
        ))
    db.commit()
    print("Seed 10 buku UTS berhasil!")