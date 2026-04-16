DISKON_BATAS = 100000
DISKON_PERSEN = 0.1

def hitung_total_belanja(harga1, harga2, harga3):
    total = harga1 + harga2 + harga3
    total = hitung_diskon(total)
    return total

def hitung_diskon(total):
    if total > DISKON_BATAS:
        return total - (total * DISKON_PERSEN)
    return total