def hitung_faktorial(n):
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

def tampilkan_deret(n):
    for i in range(n, 0, -1):
        print(hitung_faktorial(i), end=" ")
        
        for j in range(i, 0, -1):
            print(j, end=" ")
        
        # Pindah baris
        print()

try:
    n_input = int(input("n = "))
    tampilkan_deret(n_input)
except ValueError:
    print("Masukkan angka bulat yang valid.")