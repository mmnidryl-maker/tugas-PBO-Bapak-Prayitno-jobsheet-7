class InventarisBarang:
    def __init__(self):
        self._items={}
    def tambah_barang(self, kode, jumlah):
        print("sabar bos, sedang mengecek jumlah barang ini......")
        
        try:
            if not isinstance(jumlah,int) or jumlah <= 0:
                raise ValueError(f"  -> {jumlah} bukan merupakan angka integer positif")
            if kode in self._items:
                raise KeyError(f"{kode} sudah ada, soba yang lain bos")
            self._items[kode] = jumlah
            print("  -> Data berhasil ditambahkan bos")
        except ValueError:
            print("  -> pastikan masukinnya angka dan bukan negatif bos!")
            return None
        except KeyError:
            print("  -> masukin yang lain bos!")
        except Exception as e:
            print(f"  -> ERROR Lainnya: Terjadi kesalahan - {e}")
            return None
    
    def cek_stok(self, kode):
        print(f"\nMemeriksa stok untuk kode: {kode}...")
        
        try:
            stok = self._items[kode]
        except KeyError:
            print(f"  -> ERROR: Barang dengan kode '{kode}' tidak ditemukan bos!.")
        else:
            print(f"  -> Stok ditemukan bos! Jumlah stok untuk kode '{kode}' adalah: {stok}")
        finally:
            print(f"  -> Pengecekan stok untuk kode '{kode}' telah selesai dilakukan bos!.")    

if __name__ == "__main__":
    inventaris = InventarisBarang()

    # --- Skenario 1: Normal (Berhasil) ---
    print("\n--- Skenario 1: Tambah Barang Baru ---")
    inventaris.tambah_barang(1292220, 20)
    inventaris.tambah_barang(1252677, 90)

    # --- Skenario 2: Kode Sudah Ada (Memicu KeyError) ---
    print("\n--- Skenario 2: Kode Barang Kembar ---")
    try:
        inventaris.tambah_barang(1292220, 15)
    except KeyError as e:
        print(f"  [Tertangkap di Main] KeyError: {e}")

    try:
        inventaris.tambah_barang(1252677, 210)
    except KeyError as e:
        print(f"  [Tertangkap di Main] KeyError: {e}")

    # --- Skenario 3: Jumlah Tidak Valid (Memicu ValueError) ---
    print("\n--- Skenario 3: Jumlah Tidak Valid ---")
    try:
        inventaris.tambah_barang(1292221, 0)
    except ValueError as e:
        print(f"  [Tertangkap di Main] ValueError: {e}")

    try:
        inventaris.tambah_barang(1252673, -2)
    except ValueError as e:
        print(f"  [Tertangkap di Main] ValueError: {e}")

    # --- Skenario Cek Stok ---
    print("\n--- Skenario Cek Stok ---")
    inventaris.cek_stok(1292220)
    inventaris.cek_stok(9999999)