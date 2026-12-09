from sqlalchemy import CheckConstraint, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from .database import Base

class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), unique=True, nullable=False)

    items = relationship("Item", back_populates="kategori_rel")

class Item(Base):
    __tablename__ = "item"
    __table_args__ = (
        CheckConstraint("tahun_terbit > 0", name="check_tahun_terbit_positif"),
    )

    id = Column(Integer, primary_key=True, index=True)
    judul = Column(String(200), nullable=False)
    penulis = Column(String(150), nullable=False)
    tahun_terbit = Column(Integer, nullable=False)
    status = Column(String(50), nullable=False, default="Dimiliki")
    kategori_id = Column(Integer, ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False)

    kategori_rel = relationship("Kategori", back_populates="items")