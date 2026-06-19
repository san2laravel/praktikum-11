def simpan_hasil(nama_file, rata):
    with open("hasil.txt", "w") as file:
        file.write(f"Rata-rata nilai: {rata}\n")