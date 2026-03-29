def apakah_prima(angka):
    if angka < 2:
        return False
    for i in range(2, int(angka**0.5) + 1):
        if angka % i == 0:
            return False
    return True

def cari_prima_terdekat(n):
    for i in range(n - 1, 1, -1):
        if apakah_prima(i):
            return i
    return None


try:
    n = int(input("Masukkan nilai n: "))
    hasil = cari_prima_terdekat(n)

    if hasil:
        print(f"n = {n}, maka prima terdekat < {n} adalah {hasil}")
    else:
        print(f"Tidak ada bilangan prima yang lebih kecil dari {n}")
except ValueError:
    print("Masukkan angka bulat yang valid.")