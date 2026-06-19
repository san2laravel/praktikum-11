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


def hitung_rata(data):
    if len(data) == 0:
        return 0

    return sum(data.values()) / len(data)


def simpan_hasil(nama_file, rata):
    with open(nama_file, "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")


def main():
    nama_file = input("Masukkan nama file: ")

    data = baca_file(nama_file)

    if data:
        print("Data:", data)

        rata = hitung_rata(data)

        print("Rata-rata:", round(rata, 2))

        simpan_hasil("hasil.txt", round(rata, 2))

        print("Hasil disimpan di hasil.txt")


main()