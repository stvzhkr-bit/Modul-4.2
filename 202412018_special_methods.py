class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    # Representasi string
    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    # Perbandingan lebih besar
    def __gt__(self, other):
        return self.nilai > other.nilai

    # b. Panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # c. Kesetaraan berdasarkan nilai
    def __eq__(self, other):
        return self.nilai == other.nilai

    # Operasi penjumlahan nilai
    def __add__(self, other):
        return self.nilai + other.nilai

    # Operasi perkalian nilai
    def __mul__(self, faktor):
        return self.nilai * faktor


# =======================
# d. Contoh penggunaan
# =======================

m1 = Mahasiswa("Ahmad", 85)
m2 = Mahasiswa("Budi", 85)
m3 = Mahasiswa("Citra", 90)

# Representasi string
print(m1)
print(m2)
print(m3)

# Perbandingan kesetaraan nilai
print("m1 == m2 :", m1 == m2)
print("m1 == m3 :", m1 == m3)

# Operasi matematika
print("m1 + m3 =", m1 + m3)
print("m1 * 2 =", m1 * 2)

# Mengurutkan mahasiswa berdasarkan nilai (tanpa __lt__)
list_mahasiswa = [m1, m2, m3]
hasil_sort = sorted(list_mahasiswa, key=lambda x: x.nilai)

print("\nDaftar Mahasiswa setelah diurutkan berdasarkan nilai:")
for mhs in hasil_sort:
    print(mhs)

# Contoh penggunaan __len__
print("\nPanjang nama m1:", len(m1))
