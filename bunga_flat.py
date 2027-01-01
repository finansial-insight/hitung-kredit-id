def bunga_efektif(pokok, bunga_flat, tenor):
    """Ubah bunga flat per bulan menjadi cicilan dan bunga efektif per bulan."""
    cicilan = pokok / tenor + pokok * bunga_flat
    bawah, atas = 0.0, 1.0
    for _ in range(100):  # cari bunga dengan membagi dua rentang
        r = (bawah + atas) / 2
        nilai_kini = cicilan * (1 - (1 + r) ** -tenor) / r
        if nilai_kini > pokok:
            bawah = r
        else:
            atas = r
    return cicilan, r


if __name__ == "__main__":
    cicilan, r = bunga_efektif(12_000_000, 0.01, 12)
    print("Cicilan per bulan:", f"Rp{cicilan:,.0f}".replace(",", "."))
    print(f"Bunga efektif per bulan: {r:.2%}")
    print(f"Per tahun (x12): {r * 12:.2%}")
