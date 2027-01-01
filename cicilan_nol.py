def bunga_cicilan_nol(harga, diskon_tunai, tenor, admin):
    """Bunga tersembunyi per bulan pada cicilan 0%."""
    cicilan = harga / tenor
    pinjaman = harga - diskon_tunai - admin
    bawah, atas = 0.0, 1.0
    for _ in range(100):
        r = (bawah + atas) / 2
        if cicilan * (1 - (1 + r) ** -tenor) / r > pinjaman:
            bawah = r
        else:
            atas = r
    return r
