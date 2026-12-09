import { useEffect, useState } from "react";
import { KoleksiContext } from "./koleksiContext.js";

const API_URL = "http://localhost:8000";

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function muat() {
      try {
        const res = await fetch(`${API_URL}/items`);
        if (!res.ok)
          throw new Error(`Gagal memuat data (status ${res.status})`);
        setItems(await res.json());
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }
    muat();
  }, []);

  const tambah = async (item) => {
    const res = await fetch(`${API_URL}/items`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...item,
        tahunTerbit: Number(item.tahunTerbit),
      }),
    });
    if (!res.ok) throw new Error(`Gagal menambah buku (status ${res.status})`);
    const bukuBaru = await res.json();
    setItems((lama) => [...lama, bukuBaru]);
    return bukuBaru;
  };

  const ubah = async (id, item) => {
    const res = await fetch(`${API_URL}/items/${id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...item,
        tahunTerbit: Number(item.tahunTerbit),
      }),
    });
    if (!res.ok) throw new Error(`Gagal mengubah buku (status ${res.status})`);
    const bukuTerbaru = await res.json();
    setItems((lama) =>
      lama.map((b) => (b.id === String(id) ? bukuTerbaru : b)),
    );
    return bukuTerbaru;
  };

  const hapus = async (id) => {
    const res = await fetch(`${API_URL}/items/${id}`, {
      method: "DELETE",
    });
    if (!res.ok) throw new Error(`Gagal menghapus buku (status ${res.status})`);
    setItems((lama) => lama.filter((item) => item.id !== String(id)));
  };

  return (
    <KoleksiContext.Provider
      value={{ items, loading, error, tambah, ubah, hapus }}
    >
      {children}
    </KoleksiContext.Provider>
  );
}
