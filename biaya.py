from bunga_flat import bunga_efektif


def bunga_dengan_biaya(pokok, bunga_flat, tenor, biaya):
    """Bunga efektif per bulan jika biaya dipotong dari pencairan."""
    cicilan, _ = bunga_efektif(pokok, bunga_flat, tenor)
    diterima = pokok - biaya
    bawah, atas = 0.0, 1.0
    for _ in range(100):
        r = (bawah + atas) / 2
        if cicilan * (1 - (1 + r) ** -tenor) / r > diterima:
            bawah = r
        else:
            atas = r
    return diterima, r
