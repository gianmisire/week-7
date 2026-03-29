def tampilkan_matriks_angka(tinggi, lebar):
    angka = 1
    # Loop untuk mengatur baris (tinggi)
    for i in range(tinggi):
        # Loop untuk mengatur kolom (lebar)
        for j in range(lebar):
            print(angka, end=" ")
            angka += 1  # Tambah 1 setiap kali mencetak angka
        # Pindah ke baris baru setelah satu lebar terpenuhi
        print()

# Input secara dinamis
try:
    t = int(input("tinggi = "))
    l = int(input("lebar = "))
    tampilkan_matriks_angka(t, l)
except ValueError:
    print("Mohon masukkan angka bulat yang valid.")