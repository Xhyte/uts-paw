from fastapi import APIRouter, Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload
from .database import get_db
from .models import Item, Kategori

app = FastAPI(title="API Rak Buku Pribadi - UTS PAW")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

router = APIRouter()

class ItemPayload(BaseModel):
    judul: str
    kategori: str
    penulis: str
    tahunTerbit: int = Field(gt=0)
    status: str = "Dimiliki"

def format_item(item: Item) -> dict:
    return {
        "id": str(item.id),
        "judul": item.judul,
        "kategori": item.kategori_rel.nama,
        "penulis": item.penulis,
        "tahunTerbit": item.tahun_terbit,
        "status": item.status,
    }

def get_or_create_kategori(db: Session, nama_kategori: str) -> Kategori:
    nama_bersih = nama_kategori.strip()
    kat = db.scalar(select(Kategori).where(Kategori.nama.ilike(nama_bersih)))
    if not kat:
        kat = Kategori(nama=nama_bersih)
        db.add(kat)
        db.flush()
    return kat

@router.get("/kategori")
def list_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.id.asc())).all()

@router.get("/items")
def get_all_items(db: Session = Depends(get_db)):
    stmt = select(Item).options(joinedload(Item.kategori_rel)).order_by(Item.id.asc())
    items = db.scalars(stmt).all()
    return [format_item(i) for i in items]

@router.post("/items", status_code=201)
def create_item(payload: ItemPayload, db: Session = Depends(get_db)):
    kat = get_or_create_kategori(db, payload.kategori)
    buku_baru = Item(
        judul=payload.judul,
        penulis=payload.penulis,
        tahun_terbit=payload.tahunTerbit,
        status=payload.status,
        kategori_id=kat.id,
    )
    db.add(buku_baru)
    db.commit()
    db.refresh(buku_baru)
    return format_item(buku_baru)

@router.put("/items/{item_id}")
def update_item(item_id: int, payload: ItemPayload, db: Session = Depends(get_db)):
    buku = db.scalar(
        select(Item).options(joinedload(Item.kategori_rel)).where(Item.id == item_id)
    )
    if not buku:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")

    kat = get_or_create_kategori(db, payload.kategori)
    buku.judul = payload.judul
    buku.penulis = payload.penulis
    buku.tahun_terbit = payload.tahunTerbit
    buku.status = payload.status
    buku.kategori_id = kat.id

    db.commit()
    db.refresh(buku)
    return format_item(buku)

@router.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    buku = db.scalar(select(Item).where(Item.id == item_id))
    if not buku:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")

    db.delete(buku)
    db.commit()
    return {"message": f"Buku dengan id {item_id} berhasil dihapus"}

# Daftarkan router dengan dan tanpa prefix /api
app.include_router(router)
app.include_router(router, prefix="/api")