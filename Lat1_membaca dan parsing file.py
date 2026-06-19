def baca_file(nama_file):
    data = {}
    try:
        with open(nama_file, "r") as file:
            for baris in file:
                nim, nilai = baris.strip().split(",")
                data[nim] = float(nilai)
            return data
    except FileNotFoundError:
        print("File tidak ditemukan.")
    return {}

hasil = baca_file("data.txt")
print(hasil)
