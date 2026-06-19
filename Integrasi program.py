def main():
    nama_file = input("Masukkan nama file: ")
    data = baca_file(nama_file)

    if data:
        print("Data:", data)

        rata = hitung_rata(data)

        print("Rata-rata:", rata)

        simpan_hasil("hasil.txt", rata)

        print("Hasil disimpan di hasil.txt")

main()