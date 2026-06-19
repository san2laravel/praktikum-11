def hitung_rata(data):
    if len(data) == 0:
        return 0
    return sum(data.values()) / len(data)

data = {
    "A001": 80,
    "A002": 75,
    "A003": 90,
    'A004': 85
}

rata = hitung_rata(data)
print("Rata rata nilai:", rata)