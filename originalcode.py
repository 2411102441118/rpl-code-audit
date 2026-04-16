def hitung_total(a, b, c):
    x = a + b + c
    if x > 100000:
        x = x - (x * 0.1)
    print("Total:", x)
    return x